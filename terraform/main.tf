# Main Terraform Configuration for Data Pipeline Infrastructure
# Defines S3 bucket and related resources

# S3 Bucket for data pipeline
resource "aws_s3_bucket" "data_pipeline" {
  bucket = var.s3_bucket_name

  tags = {
    Name        = var.s3_bucket_name
    Environment = var.environment_tag
    Project     = var.project_name
  }
}

# Enable versioning on the S3 bucket (optional but recommended)
resource "aws_s3_bucket_versioning" "data_pipeline" {
  bucket = aws_s3_bucket.data_pipeline.id

  versioning_configuration {
    status = "Enabled"
  }
}

# Create 'raw' prefix (folder) in the S3 bucket using a placeholder object
resource "aws_s3_object" "raw_prefix" {
  bucket = aws_s3_bucket.data_pipeline.id
  key    = "raw/.gitkeep"
  source = "/dev/null"

  depends_on = [aws_s3_bucket.data_pipeline]
}

# Create 'processed' prefix (folder) in the S3 bucket using a placeholder object
resource "aws_s3_object" "processed_prefix" {
  bucket = aws_s3_bucket.data_pipeline.id
  key    = "processed/.gitkeep"
  source = "/dev/null"

  depends_on = [aws_s3_bucket.data_pipeline]
}

# S3 Bucket Public Access Block (restricting public access)
resource "aws_s3_bucket_public_access_block" "data_pipeline" {
  bucket = aws_s3_bucket.data_pipeline.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
