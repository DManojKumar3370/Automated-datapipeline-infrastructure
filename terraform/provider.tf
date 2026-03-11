# Terraform AWS Provider Configuration for LocalStack
# This configuration points to LocalStack instead of real AWS

terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  required_version = ">= 1.0"
}

provider "aws" {
  region = var.aws_region

  # Configure the AWS provider to connect to LocalStack
  access_key                  = var.aws_access_key
  secret_key                  = var.aws_secret_key
  skip_credentials_validation = true
  skip_metadata_api_check     = true
  skip_requesting_account_id  = true

  # Point endpoints to LocalStack service and use path-style addressing
  endpoints {
    s3 = var.localstack_endpoint_url
  }

  # Force S3 path style addressing (required for LocalStack)
  s3_use_path_style = true
}
