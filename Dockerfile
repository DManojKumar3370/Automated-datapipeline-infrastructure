# Use official Python runtime as base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements file
COPY etl/requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy ETL application
COPY etl/etl.py .

# Create non-root user for security
RUN useradd -m -u 1000 etl_user && chown -R etl_user:etl_user /app

# Switch to non-root user
USER etl_user

# Set environment variables with defaults
ENV AWS_ENDPOINT_URL=""
ENV AWS_ACCESS_KEY_ID="test"
ENV AWS_SECRET_ACCESS_KEY="test"
ENV AWS_DEFAULT_REGION="us-east-1"
ENV S3_BUCKET_NAME="data-pipeline-bucket"
ENV S3_RAW_PREFIX="raw/"
ENV S3_PROCESSED_PREFIX="processed/"

# Run the ETL script
ENTRYPOINT ["python", "etl.py"]
