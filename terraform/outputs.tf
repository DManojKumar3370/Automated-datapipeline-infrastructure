# Terraform Outputs
# Exposes important values after infrastructure is provisioned

output "s3_bucket_name" {
  description = "Name of the S3 bucket created"
  value       = aws_s3_bucket.data_pipeline.id
}

output "s3_bucket_arn" {
  description = "ARN of the S3 bucket"
  value       = aws_s3_bucket.data_pipeline.arn
}

output "s3_bucket_region" {
  description = "Region where S3 bucket is created"
  value       = var.aws_region
}

output "raw_data_prefix" {
  description = "S3 prefix for raw data"
  value       = "raw/"
}

output "processed_data_prefix" {
  description = "S3 prefix for processed data"
  value       = "processed/"
}
