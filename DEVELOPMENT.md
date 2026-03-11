# Local Development Configuration

This file contains useful commands and information for local development.

## Quick Start Commands

### Start Everything
```bash
docker-compose up --build
```

### Stop Everything
```bash
docker-compose down
```

### Clean Everything
```bash
docker-compose down -v
rm -rf terraform/.terraform terraform/.terraform.lock.hcl terraform/tfplan terraform/terraform.tfstate*
```

### View Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f localstack
docker-compose logs -f terraform
docker-compose logs -f etl
```

### Debugging

#### Check LocalStack Health
```bash
curl http://localhost:4566/_localstack/health
```

#### List S3 Buckets
```bash
aws s3 ls --endpoint-url http://localhost:4566
```

#### List Objects in Bucket
```bash
aws s3 ls s3://data-pipeline-bucket/raw/ --endpoint-url http://localhost:4566
aws s3 ls s3://data-pipeline-bucket/processed/ --endpoint-url http://localhost:4566
```

#### Upload File to S3
```bash
aws s3 cp sample_data/sample.csv \
  s3://data-pipeline-bucket/raw/sample.csv \
  --endpoint-url http://localhost:4566
```

#### Download File from S3
```bash
aws s3 cp \
  s3://data-pipeline-bucket/processed/processed_data_*.csv \
  ./output.csv \
  --endpoint-url http://localhost:4566
```

#### View Terraform State
```bash
cd terraform
terraform show
```

#### Force Terraform Destroy
```bash
cd terraform
terraform destroy -auto-approve
```

### Running ETL Manually
```bash
docker run --rm \
  --network host \
  --env AWS_ENDPOINT_URL=http://localhost:4566 \
  --env AWS_ACCESS_KEY_ID=test \
  --env AWS_SECRET_ACCESS_KEY=test \
  --env AWS_DEFAULT_REGION=us-east-1 \
  --env S3_BUCKET_NAME=data-pipeline-bucket \
  --env S3_RAW_PREFIX=raw/ \
  --env S3_PROCESSED_PREFIX=processed/ \
  data-pipeline-etl:latest
```

### Building Docker Image Only
```bash
docker build -t data-pipeline-etl:latest .
```

### Interactive Container Debugging
```bash
docker run -it --rm \
  --network host \
  --env AWS_ENDPOINT_URL=http://localhost:4566 \
  data-pipeline-etl:latest /bin/bash
```

## Environment Variables Reference

### For Terraform
```bash
TF_VAR_aws_region="us-east-1"
TF_VAR_s3_bucket_name="data-pipeline-bucket"
TF_VAR_localstack_endpoint_url="http://localstack:4566"
TF_VAR_aws_access_key="test"
TF_VAR_aws_secret_key="test"
```

### For ETL Application
```bash
AWS_ENDPOINT_URL="http://localhost:4566"           # or http://localstack:4566 in Docker
AWS_ACCESS_KEY_ID="test"
AWS_SECRET_ACCESS_KEY="test"
AWS_DEFAULT_REGION="us-east-1"
S3_BUCKET_NAME="data-pipeline-bucket"
S3_RAW_PREFIX="raw/"
S3_PROCESSED_PREFIX="processed/"
```

## Docker Compose Service Names

When inside Docker containers, use these service names to communicate:
- LocalStack API: `http://localstack:4566`
- Terraform: `http://terraform:8500` (if applicable)

## Useful Docker Commands

```bash
# List running containers
docker ps

# View container logs
docker logs <container-name>

# Execute command in running container
docker exec -it <container-name> <command>

# Remove all stopped containers
docker container prune

# Remove unused images
docker image prune

# View Docker resource usage
docker stats

# Inspect network
docker network inspect pipeline-network
```

## Terraform Commands Reference

```bash
# Initialize workflow directory
terraform init

# Validate configuration
terraform validate

# Generate execution plan
terraform plan

# Apply configuration changes
terraform apply

# Show current state
terraform show

# Format configuration
terraform fmt

# Remove all managed objects
terraform destroy

# View outputs
terraform output
```

## AWS CLI with LocalStack

```bash
# Set alias for convenience
alias awslocalstack='aws --endpoint-url=http://localhost:4566'

# Create S3 bucket
awslocalstack s3 mb s3://my-bucket

# List buckets
awslocalstack s3 ls

# Upload file
awslocalstack s3 cp file.txt s3://my-bucket/file.txt

# Download file
awslocalstack s3 cp s3://my-bucket/file.txt ./file.txt

# Sync directory
awslocalstack s3 sync ./local-folder s3://my-bucket/remote-folder
```

## Common Issues and Solutions

### Issue: "docker-compose: command not found"
**Solution**: Install Docker Desktop or use `docker compose` (without hyphen)

### Issue: "Cannot connect to Docker daemon"
**Solution**: Start Docker Desktop or Docker daemon service

### Issue: "Building locally without Docker"
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r etl/requirements.txt
python etl/etl.py
```

### Issue: "Terraform state conflicts"
**Solution**: 
```bash
cd terraform
rm -rf .terraform terraform.tfstate*
terraform init
```

## Performance Tips

- Use `docker-compose up -d` to run in detached mode
- Use `docker-compose logs -f` to stream logs
- Use `docker-compose --profile <name>` for conditional services
- Use `docker build --no-cache` to force rebuild

## Persistence and Cleanup

```bash
# View Docker volumes
docker volume ls

# Remove specific volume
docker volume rm localstack_volume

# Remove all unused volumes
docker volume prune

# Clean up everything
docker system prune -a
```

## Git Workflow

```bash
# Check status
git status

# Stage all changes
git add .

# Commit changes
git commit -m "Add feature description"

# Push to main
git push origin main

# View recent commits
git log --oneline -10
```
