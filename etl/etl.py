#!/usr/bin/env python3
"""
ETL Application for Data Pipeline Infrastructure
Extracts data from S3 'raw' prefix, transforms it, and loads to 'processed' prefix
"""

import os
import sys
import logging
from datetime import datetime
import pandas as pd
import boto3
from io import BytesIO

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def get_s3_client():
    """
    Create and return an S3 client configured for LocalStack or AWS
    Uses environment variables for configuration
    """
    s3_endpoint_url = os.getenv('AWS_ENDPOINT_URL', 'http://localstack:4566')
    aws_access_key = os.getenv('AWS_ACCESS_KEY_ID', 'test')
    aws_secret_key = os.getenv('AWS_SECRET_ACCESS_KEY', 'test')
    aws_region = os.getenv('AWS_DEFAULT_REGION', 'us-east-1')

    logger.info(f"Connecting to S3 endpoint: {s3_endpoint_url}")
    logger.info(f"Using region: {aws_region}")

    try:
        s3_client = boto3.client(
            's3',
            endpoint_url=s3_endpoint_url,
            aws_access_key_id=aws_access_key,
            aws_secret_access_key=aws_secret_key,
            region_name=aws_region
        )
        logger.info("S3 client created successfully")
        return s3_client
    except Exception as e:
        logger.error(f"Failed to create S3 client: {str(e)}")
        sys.exit(1)


def list_s3_objects(s3_client, bucket_name, prefix):
    """List objects in S3 bucket with given prefix"""
    try:
        response = s3_client.list_objects_v2(Bucket=bucket_name, Prefix=prefix)
        objects = response.get('Contents', [])
        logger.info(f"Found {len(objects)} objects in s3://{bucket_name}/{prefix}")
        return [obj['Key'] for obj in objects if obj['Key'] != f"{prefix}/"]
    except Exception as e:
        logger.error(f"Error listing S3 objects: {str(e)}")
        return []


def extract_data(s3_client, bucket_name, raw_prefix):
    """
    Extract CSV files from S3 'raw' prefix
    Returns a combined dataframe
    """
    logger.info("Starting data extraction...")
    
    csv_files = list_s3_objects(s3_client, bucket_name, raw_prefix)
    csv_files = [f for f in csv_files if f.endswith('.csv')]
    
    if not csv_files:
        logger.warning("No CSV files found in raw prefix")
        return None
    
    logger.info(f"Found {len(csv_files)} CSV files to process")
    
    dataframes = []
    for file_key in csv_files:
        try:
            logger.info(f"Extracting: {file_key}")
            response = s3_client.get_object(Bucket=bucket_name, Key=file_key)
            df = pd.read_csv(BytesIO(response['Body'].read()))
            logger.info(f"Successfully read {len(df)} rows from {file_key}")
            dataframes.append(df)
        except Exception as e:
            logger.error(f"Error reading {file_key}: {str(e)}")
            continue
    
    if not dataframes:
        logger.error("No dataframes were successfully read")
        return None
    
    # Combine all dataframes
    combined_df = pd.concat(dataframes, ignore_index=True)
    logger.info(f"Combined extracted data: {len(combined_df)} rows, {len(combined_df.columns)} columns")
    
    return combined_df


def transform_data(df):
    """
    Transform the extracted data:
    - Remove rows with null values in critical columns
    - Add a computed column with timestamp
    - Filter rows based on basic criteria
    """
    if df is None or df.empty:
        logger.warning("No data to transform")
        return None
    
    logger.info("Starting data transformation...")
    initial_rows = len(df)
    
    # Drop rows with null values (optional - depends on data quality requirements)
    df = df.dropna()
    logger.info(f"Removed {initial_rows - len(df)} rows with null values")
    
    # Add a processing timestamp column
    df['processed_timestamp'] = datetime.now().isoformat()
    logger.info("Added processed_timestamp column")
    
    # Example transformation: Filter rows based on a simple condition
    # This example filters if there's a numeric column called 'value'
    numeric_columns = df.select_dtypes(include=['number']).columns.tolist()
    
    if numeric_columns:
        # Example: keep rows where the first numeric column is not zero
        first_numeric = numeric_columns[0]
        df = df[df[first_numeric] != 0]
        logger.info(f"Filtered data based on {first_numeric} != 0")
    
    # Add a data quality flag column
    df['quality_check_passed'] = True
    logger.info("Added quality_check_passed column")
    
    logger.info(f"Transformation complete: {len(df)} rows, {len(df.columns)} columns")
    
    return df


def load_data(s3_client, bucket_name, processed_prefix, df):
    """
    Load transformed data to S3 'processed' prefix
    """
    if df is None or df.empty:
        logger.error("No data to load")
        return False
    
    logger.info("Starting data load...")
    
    try:
        # Generate output filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_filename = f"processed_data_{timestamp}.csv"
        output_key = f"{processed_prefix}{output_filename}"
        
        # Convert dataframe to CSV bytes
        csv_buffer = BytesIO()
        df.to_csv(csv_buffer, index=False)
        csv_buffer.seek(0)
        
        # Upload to S3
        s3_client.put_object(
            Bucket=bucket_name,
            Key=output_key,
            Body=csv_buffer.getvalue(),
            ContentType='text/csv'
        )
        
        logger.info(f"Successfully loaded data to s3://{bucket_name}/{output_key}")
        logger.info(f"Output file size: {len(csv_buffer.getvalue())} bytes")
        logger.info(f"Output rows: {len(df)}, columns: {len(df.columns)}")
        
        return True
    except Exception as e:
        logger.error(f"Error loading data to S3: {str(e)}")
        return False


def main():
    """
    Main ETL orchestration function
    """
    logger.info("="*60)
    logger.info("DATA PIPELINE ETL PROCESS STARTED")
    logger.info("="*60)
    
    # Get configuration from environment variables
    bucket_name = os.getenv('S3_BUCKET_NAME', 'data-pipeline-bucket')
    raw_prefix = os.getenv('S3_RAW_PREFIX', 'raw/')
    processed_prefix = os.getenv('S3_PROCESSED_PREFIX', 'processed/')
    
    logger.info(f"Configuration: Bucket={bucket_name}, Raw Prefix={raw_prefix}, Processed Prefix={processed_prefix}")
    
    # Create S3 client
    s3_client = get_s3_client()
    
    # Extract
    raw_data = extract_data(s3_client, bucket_name, raw_prefix)
    if raw_data is None:
        logger.error("Extraction failed. Exiting.")
        sys.exit(1)
    
    # Transform
    transformed_data = transform_data(raw_data)
    if transformed_data is None:
        logger.error("Transformation failed. Exiting.")
        sys.exit(1)
    
    # Load
    success = load_data(s3_client, bucket_name, processed_prefix, transformed_data)
    
    if success:
        logger.info("="*60)
        logger.info("DATA PIPELINE ETL PROCESS COMPLETED SUCCESSFULLY")
        logger.info("="*60)
        sys.exit(0)
    else:
        logger.error("="*60)
        logger.error("DATA PIPELINE ETL PROCESS FAILED")
        logger.error("="*60)
        sys.exit(1)


if __name__ == "__main__":
    main()
