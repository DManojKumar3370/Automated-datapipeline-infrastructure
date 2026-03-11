# Terraform Variables for Infrastructure Configuration
# These variables make the infrastructure reusable and configurable

variable "aws_region" {
  description = "AWS region for resource deployment"
  type        = string
  default     = "us-east-1"
}

variable "aws_access_key" {
  description = "AWS access key (dummy value for LocalStack)"
  type        = string
  default     = "test"
  sensitive   = true
}

variable "aws_secret_key" {
  description = "AWS secret key (dummy value for LocalStack)"
  type        = string
  default     = "test"
  sensitive   = true
}

variable "s3_bucket_name" {
  description = "Name of the S3 bucket for data pipeline"
  type        = string
  default     = "data-pipeline-bucket"
}

variable "localstack_endpoint_url" {
  description = "URL of the LocalStack endpoint"
  type        = string
  default     = "http://localstack:4566"
}

variable "environment_tag" {
  description = "Environment tag for resources"
  type        = string
  default     = "development"
}

variable "project_name" {
  description = "Project name for resource naming"
  type        = string
  default     = "data-pipeline"
}
