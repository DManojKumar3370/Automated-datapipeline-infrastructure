# Automated Data Pipeline Infrastructure with Terraform, Docker, and LocalStack

A complete, production-ready data pipeline infrastructure project that demonstrates modern DataOps practices. This project defines cloud resources using Infrastructure as Code, containerizes an ETL process, and orchestrates the entire deployment using CI/CD automation.

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Project Structure](#project-structure)
- [Local Development Setup](#local-development-setup)
- [Running the Pipeline](#running-the-pipeline)
- [Component Details](#component-details)
- [CI/CD Pipeline](#cicd-pipeline)
- [Testing & Verification](#testing--verification)
- [Troubleshooting](#troubleshooting)
- [Future Enhancements](#future-enhancements)

## 🎯 Overview

This project bridges the gap between data engineering and DevOps by implementing a complete, automated data pipeline system. Instead of manual script execution, we've built a professional, version-controlled infrastructure that handles the entire lifecycle of:

- **Infrastructure Provisioning** - S3 buckets and related resources
- **Data Processing** - Extract, Transform, Load (ETL) operations
- **Container Orchestration** - Docker containerization and composition
- **Continuous Integration** - Automated testing and validation
- **Continuous Deployment** - Automated infrastructure and application deployment

### Key Technologies

- **Terraform** - Infrastructure as Code for AWS resource provisioning
- **Docker** - Containerization of the ETL application
- **LocalStack** - Local AWS service emulation for cost-free development
- **GitHub Actions** - CI/CD automation
- **Python** - ETL application development with Pandas and Boto3

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                   GitHub Repository                         │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────────┐                                       │
│  │   Source Code    │                                       │
│  │  - Terraform IaC  │                                       │
│  │  - Python ETL    │                                       │
│  │  - Dockerfile    │                                       │
│  └──────────────────┘                                       │
│           │                                                  │
└───────────┼──────────────────────────────────────────────────┘
            │
            │ (Push to main branch)
            ↓
┌─────────────────────────────────────────────────────────────┐
│            GitHub Actions CI/CD Pipeline                    │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  1. Start LocalStack Service (AWS Emulator)                │
│  2. Initialize Terraform                                    │
│  3. Validate & Plan Infrastructure                         │
│  4. Apply Terraform (Create S3 Bucket)                     │
│  5. Build Docker Image                                      │
│  6. Run ETL Container                                       │
│  7. Verify Output in S3                                     │
│                                                              │
└─────────────────────────────────────────────────────────────┘
            │
            ↓
┌─────────────────────────────────────────────────────────────┐
│        LocalStack (Local AWS Services)                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌────────────────────────────────────────────────────┐    │
│  │              AWS S3 Bucket                          │    │
│  │  ┌──────────────┐      ┌──────────────────┐        │    │
│  │  │ raw/         │      │ processed/       │        │    │
│  │  │ sample.csv   │──→   │ processed_*.csv  │        │    │
│  │  └──────────────┘      └──────────────────┘        │    │
│  │       (Input)              (Output)                 │    │
│  └────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### Data Flow

```
Raw CSV (Input)
    │
    ↓
┌──────────────────────────────────────────────┐
│  ETL Application                             │
│  ┌─────────────┐  ┌──────────┐  ┌─────────┐ │
│  │  Extract    │→ │Transform │→ │  Load   │ │
│  │  from S3    │  │  Data    │  │  to S3  │ │
│  └─────────────┘  └──────────┘  └─────────┘ │
│                                              │
│  Transformations Applied:                   │
│  - Remove null values                       │
│  - Add processing timestamp                 │
│  - Filter rows (value != 0)                │
│  - Add quality check flag                   │
└──────────────────────────────────────────────┘
    │
    ↓
Processed CSV (Output)
```

## 📦 Prerequisites

### For Local Development
- **Docker** (v20.10+) - For containerization
- **Docker Compose** (v2.0+) - For local orchestration
- **Terraform** (v1.0+) - For infrastructure provisioning
- **AWS CLI** (v2.0+) - For S3 operations and verification
- **Python** (v3.9+) - For running scripts locally (optional)

### For CI/CD (GitHub)
- Valid GitHub repository
- GitHub Actions enabled (enabled by default)
- No additional secrets required (uses dummy credentials for LocalStack)

### Installation (macOS with Homebrew)
```bash
# Install required tools
brew install docker docker-compose terraform awscli

# Verify installations
docker --version
docker-compose --version
terraform --version
aws --version
```

### Installation (Linux - Ubuntu/Debian)
```bash
# Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Terraform
wget https://releases.hashicorp.com/terraform/1.5.0/terraform_1.5.0_linux_amd64.zip
unzip terraform_1.5.0_linux_amd64.zip
sudo mv terraform /usr/local/bin/

# AWS CLI
sudo apt-get install awscli
```

### Installation (Windows)
```powershell
# Using Chocolatey (recommended)
choco install docker-desktop docker-compose terraform awscli

# Or download installers manually from:
# - https://www.docker.com/products/docker-desktop
# - https://www.terraform.io/downloads
# - https://aws.amazon.com/cli/
```

## 📋 Project Structure

```
.
├── .github/
│   └── workflows/
│       └── pipeline.yml              # GitHub Actions CI/CD workflow
├── terraform/
│   ├── provider.tf                  # AWS provider configuration for LocalStack
│   ├── variables.tf                 # Terraform variables
│   ├── main.tf                      # S3 bucket and related resources
│   └── outputs.tf                   # Terraform outputs
├── etl/
│   ├── etl.py                       # Python ETL application
│   └── requirements.txt             # Python dependencies
├── sample_data/
│   └── sample.csv                   # Sample input data
├── Dockerfile                        # Container image definition
├── docker-compose.yml               # Local orchestration
├── .dockerignore                    # Files to exclude from Docker build
├── .gitignore                       # Git ignore rules
└── README.md                        # This file
```

## 🚀 Local Development Setup

### Step 1: Clone the Repository

```bash
# Clone the repository
git clone https://github.com/your-username/automated-datapipeline-infrastructure.git
cd automated-datapipeline-infrastructure

# Navigate to project directory
cd path/to/project
```

### Step 2: Verify Prerequisites

```bash
# Check Docker
docker --version
docker run hello-world  # Verify Docker daemon is running

# Check Docker Compose
docker-compose --version

# Check Terraform
terraform --version

# Check AWS CLI
aws --version
```

### Step 3: Configure AWS CLI for LocalStack (Optional)

Create a local AWS profile for LocalStack:

```bash
# Configure AWS CLI
aws configure --profile localstack

# When prompted:
# AWS Access Key ID: test
# AWS Secret Access Key: test
# Default region name: us-east-1
# Default output format: json
```

### Step 4: Review Configuration

Check `terraform/variables.tf` for default values:

```hcl
variable "s3_bucket_name" {
  default = "data-pipeline-bucket"
}

variable "localstack_endpoint_url" {
  default = "http://localstack:4566"
}
```

Adjust these values in `docker-compose.yml` if needed:

```yaml
environment:
  - TF_VAR_s3_bucket_name=data-pipeline-bucket
  - TF_VAR_localstack_endpoint_url=http://localstack:4566
```

## ▶️ Running the Pipeline

### Option 1: Full Stack with Docker Compose (Recommended for Local Development)

```bash
# Start all services (LocalStack, Terraform, ETL)
docker-compose up --build

# Expected output sequence:
# 1. LocalStack container starts
# 2. Terraform initializes, validates, plans, and applies
# 3. S3 bucket "data-pipeline-bucket" is created
# 4. ETL container builds and runs
# 5. Sample data is processed
# 6. Output verification occurs

# To view logs from a specific service:
docker-compose logs localstack
docker-compose logs terraform
docker-compose logs etl

# To stop all services:
docker-compose down

# To reset and start fresh:
docker-compose down -v  # Remove volumes
docker-compose up --build
```

### Option 2: Manual Step-by-Step (for Debugging)

```bash
# Step 1: Start LocalStack only
docker-compose up -d localstack

# Step 2: Initialize Terraform
cd terraform
terraform init

# Step 3: Plan infrastructure
terraform plan

# Step 4: Apply infrastructure
terraform apply -auto-approve

# Step 5: Build Docker image
cd ..
docker build -t data-pipeline-etl:latest .

# Step 6: Create sample data
mkdir -p sample_data
cat > sample_data/sample.csv << 'EOF'
id,name,value,email
1,John Doe,100,john@example.com
2,Jane Smith,200,jane@example.com
3,Bob Johnson,150,bob@example.com
EOF

# Step 7: Upload sample data to S3
aws s3 cp sample_data/sample.csv \
  s3://data-pipeline-bucket/raw/sample.csv \
  --endpoint-url http://localhost:4566

# Step 8: Run ETL container
docker run \
  --network host \
  --env AWS_ENDPOINT_URL=http://localhost:4566 \
  --env AWS_ACCESS_KEY_ID=test \
  --env AWS_SECRET_ACCESS_KEY=test \
  --env S3_BUCKET_NAME=data-pipeline-bucket \
  data-pipeline-etl:latest

# Step 9: Verify output
aws s3 ls s3://data-pipeline-bucket/processed/ \
  --endpoint-url http://localhost:4566
```

### Option 3: Run ETL Only (with existing infrastructure)

```bash
# If infrastructure is already provisioned:
docker run \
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

## 🔧 Component Details

### Terraform Configuration

**Provider Configuration** (`terraform/provider.tf`):
- Configures AWS provider to use LocalStack endpoint
- Uses dummy credentials (test/test)
- Points all S3 operations to LocalStack's port 4566

**Resources** (`terraform/main.tf`):
- **aws_s3_bucket**: Main data pipeline bucket
- **aws_s3_bucket_versioning**: Enable version control
- **aws_s3_object**: Create 'raw/' and 'processed/' prefixes
- **aws_s3_bucket_public_access_block**: Security controls

**Variables** (`terraform/variables.tf`):
- `aws_region`: AWS region (default: us-east-1)
- `s3_bucket_name`: S3 bucket name (default: data-pipeline-bucket)
- `localstack_endpoint_url`: LocalStack endpoint (default: http://localstack:4566)
- `environment_tag`: Environment label (default: development)

### ETL Application

**Python Script** (`etl/etl.py`):

1. **Extract Phase**:
   - Connects to S3 using Boto3
   - Lists all CSV files in the 'raw/' prefix
   - Reads CSV files into Pandas DataFrames

2. **Transform Phase**:
   - Removes rows with null values
   - Adds `processed_timestamp` column with ISO format datetime
   - Filters rows where numeric columns are not zero
   - Adds `quality_check_passed` flag column

3. **Load Phase**:
   - Converts DataFrame to CSV format
   - Uploads to 'processed/' prefix with timestamp in filename
   - Includes comprehensive logging

**Configuration** via environment variables:
```bash
AWS_ENDPOINT_URL              # LocalStack S3 endpoint
AWS_ACCESS_KEY_ID             # AWS credentials (dummy for LocalStack)
AWS_SECRET_ACCESS_KEY         # AWS credentials (dummy for LocalStack)
AWS_DEFAULT_REGION            # AWS region
S3_BUCKET_NAME                # Target S3 bucket
S3_RAW_PREFIX                 # Input data prefix
S3_PROCESSED_PREFIX           # Output data prefix
```

### Docker Configuration

**Dockerfile**:
- Base image: `python:3.11-slim`
- Installs Python dependencies from requirements.txt
- Runs as non-root user (etl_user) for security
- Sets environment variable defaults
- Entrypoint: Executes etl.py script

**Requirements** (`etl/requirements.txt`):
- `boto3==1.28.85` - AWS SDK for Python
- `pandas==2.0.3` - Data manipulation library
- `botocore==1.31.85` - Boto3 dependency

### Docker Compose Orchestration

**Services**:

1. **localstack**: 
   - Image: localstack/localstack:latest
   - Port: 4566 (API Gateway)
   - Services: S3
   - Health check: enabled

2. **terraform**:
   - Image: hashicorp/terraform:latest
   - Operations: init, validate, plan, apply
   - Depends on: localstack (healthy)
   - Network: pipeline-network

3. **etl**:
   - Built from: Dockerfile
   - Depends on: localstack (healthy), terraform (completed)
   - Environment: S3 configuration
   - Network: pipeline-network

**Network**:
- Bridge network named `pipeline-network`
- Allows containers to communicate using service names as hostnames

## 🔄 CI/CD Pipeline

### GitHub Actions Workflow Overview

**Trigger**: Push to `main` branch or pull request

**Environment Variables**:
```yaml
AWS_REGION: us-east-1
AWS_ACCESS_KEY_ID: test
AWS_SECRET_ACCESS_KEY: test
S3_BUCKET_NAME: data-pipeline-bucket
LOCALSTACK_ENDPOINT: http://localstack:4566
```

### Workflow Steps (in order)

1. **Checkout Code**
   - Clones the repository

2. **Setup Tools**
   - Set up Terraform (v1.5.0)
   - Set up Python (v3.11)
   - Setup Docker buildx
   - Install AWS CLI

3. **Wait for LocalStack**
   - Polls health endpoint until service is ready
   - 30 attempts with 2-second intervals

4. **Terraform Workflow**
   - `terraform init`: Initialize working directory
   - `terraform validate`: Check configuration syntax
   - `terraform plan`: Preview infrastructure changes
   - `terraform apply`: Provision S3 bucket

5. **Verification**
   - Verify S3 bucket creation
   - List buckets to confirm

6. **Docker Build**
   - Build image tagged as `data-pipeline-etl:latest`

7. **Sample Data Preparation**
   - Create sample CSV file
   - Upload to S3 raw/ prefix

8. **ETL Execution**
   - Run ETL container with LocalStack environment variables
   - Continue on error to allow testing even if no input data

9. **Output Verification**
   - List objects in processed/ prefix
   - Check for CSV files
   - Report success

10. **Summary**
    - Display Terraform outputs
    - Show workflow summary

### Viewing Workflow Results

1. Go to your GitHub repository
2. Click "Actions" tab
3. Find the workflow run for your push
4. Click on the run to see detailed logs
5. Expand each step to view output

## ✅ Testing & Verification

### Local Testing

```bash
# Test 1: Verify LocalStack is running
curl http://localhost:4566/_localstack/health

# Test 2: Verify S3 bucket exists
aws s3 ls --endpoint-url http://localhost:4566 | grep data-pipeline

# Test 3: Verify Terraform state
cd terraform && terraform show && cd ..

# Test 4: Upload test file
aws s3 cp sample_data/sample.csv \
  s3://data-pipeline-bucket/raw/test.csv \
  --endpoint-url http://localhost:4566

# Test 5: Run ETL manually
docker run \
  --network host \
  --env AWS_ENDPOINT_URL=http://localhost:4566 \
  --env S3_BUCKET_NAME=data-pipeline-bucket \
  data-pipeline-etl:latest

# Test 6: Verify output
aws s3 ls s3://data-pipeline-bucket/processed/ \
  --endpoint-url http://localhost:4566
aws s3 cp s3://data-pipeline-bucket/processed/processed_data_*.csv \
  /tmp/output.csv \
  --endpoint-url http://localhost:4566
```

### Expected Output

After successful execution, you should see:

```
✓ Infrastructure Code Validated (Terraform)
✓ Infrastructure Provisioned in LocalStack (S3 Bucket)
✓ Docker Image Built Successfully
✓ ETL Application Executed
✓ Output Verification Attempted
```

### Logs Review

```bash
# View Terraform logs
docker-compose logs terraform

# View ETL application logs
docker-compose logs etl

# View LocalStack logs
docker-compose logs localstack

# View specific service startup logs
docker-compose logs -f localstack
```

## 🐛 Troubleshooting

### Issue: "LocalStack is not responding"

**Solution**:
```bash
# Check if LocalStack container is running
docker ps | grep localstack

# View LocalStack logs
docker logs data-pipeline-localstack

# Manually start LocalStack
docker run -p 4566:4566 \
  -e SERVICES=s3 \
  -e DEBUG=1 \
  localstack/localstack:latest

# Test connectivity
curl http://localhost:4566/_localstack/health
```

### Issue: "Terraform apply fails"

**Solution**:
```bash
# Check Terraform logs
docker-compose logs terraform

# Verify LocalStack is healthy
curl http://localhost:4566/_localstack/health

# Re-initialize Terraform
cd terraform
rm -rf .terraform .terraform.lock.hcl
terraform init
terraform validate
```

### Issue: "Docker build fails"

**Solution**:
```bash
# Check Docker daemon
docker ps

# Build with verbose output
docker build -t data-pipeline-etl:latest . --verbose

# Check for syntax errors in Dockerfile
# Ensure all files exist before build

# Check disk space
docker system df
```

### Issue: "ETL container exits immediately"

**Solution**:
```bash
# View container logs
docker logs data-pipeline-etl

# Run container interactively
docker run -it \
  --network host \
  --env AWS_ENDPOINT_URL=http://localhost:4566 \
  data-pipeline-etl:latest bash

# Check S3 connectivity
aws s3 ls --endpoint-url http://localhost:4566
```

### Issue: "S3 bucket not found"

**Solution**:
```bash
# List all buckets
aws s3api list-buckets --endpoint-url http://localhost:4566

# Verify bucket name matches configuration
grep "S3_BUCKET_NAME" .github/workflows/pipeline.yml

# Check Terraform outputs
cd terraform && terraform output && cd ..
```

### Issue: "GitHub Actions workflow fails"

**Solution**:
1. Check Actions tab in GitHub repository
2. Review error message in failed step
3. Common issues:
   - LocalStack service not starting: Increase health check timeout
   - Out of memory: Increase free space on runner
   - Network issues: Check docker network configuration
4. Re-run workflow with debug logging enabled

## 🚀 Future Enhancements

### Phase 1: Enhanced ETL
- [ ] Support multiple input formats (JSON, Parquet, Excel)
- [ ] Add data validation rules
- [ ] Implement error handling with dead letter queues
- [ ] Add data quality metrics and reporting

### Phase 2: Monitoring & Logging
- [ ] Integrate CloudWatch logging
- [ ] Add Prometheus metrics collection
- [ ] Implement email notifications
- [ ] Create Grafana dashboards

### Phase 3: Advanced Infrastructure
- [ ] Multi-environment support (dev, staging, prod)
- [ ] Auto-scaling configurations
- [ ] VPC and network security setup
- [ ] RDS database integration

### Phase 4: Data Operations
- [ ] Apache Airflow DAG orchestration
- [ ] Data lineage tracking
- [ ] DataBook data catalog integration
- [ ] Advanced scheduling and retries

### Phase 5: Testing & Validation
- [ ] Unit tests for ETL functions
- [ ] Integration tests with LocalStack
- [ ] Data quality tests
- [ ] Performance benchmarking

### Phase 6: Production Deployment
- [ ] Deploy to real AWS environment
- [ ] Implement AWS Lambda for serverless ETL
- [ ] Set up AWS Glue for data cataloging
- [ ] Configure S3 lifecycle policies

## 📚 Learning Resources

- [Terraform AWS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest)
- [LocalStack Documentation](https://docs.localstack.cloud/)
- [Docker Documentation](https://docs.docker.com/)
- [GitHub Actions](https://docs.github.com/en/actions)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Boto3 Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)

## 📄 License

This project is open source and available under the MIT License.

## 👥 Support

For issues, questions, or contributions:

1. **GitHub Issues**: Open an issue in the repository
2. **Pull Requests**: Submit your improvements
3. **Documentation**: Update README.md with more details
4. **Examples**: Add new use cases or configurations

## ✨ Acknowledgments

- Infrastructure as Code principles
- DevOps best practices
- Cloud-native data engineering patterns
- Open-source community tools and resources

---

**Last Updated**: March 2026

**Version**: 1.0.0

**Status**: ✅ Production-Ready
