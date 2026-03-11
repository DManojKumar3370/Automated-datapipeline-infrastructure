# Project Architecture & Implementation Details

## Complete System Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                     GitHub Repository                               │
│  https://github.com/your-username/automated-datapipeline            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │              Source Code Structure                           │   │
│  │                                                               │   │
│  │  /terraform              IaC Configuration                  │   │
│  │    ├── provider.tf       AWS provider (LocalStack)           │   │
│  │    ├── variables.tf      Configuration variables            │   │
│  │    ├── main.tf           S3 bucket resources                 │   │
│  │    └── outputs.tf        Output values                       │   │
│  │                                                               │   │
│  │  /etl                    Python Application                 │   │
│  │    ├── etl.py            ETL script logic                    │   │
│  │    └── requirements.txt  Dependencies                        │   │
│  │                                                               │   │
│  │  /sample_data            Test Data                          │   │
│  │    └── sample.csv        Input test file                     │   │
│  │                                                               │   │
│  │  /.github/workflows      CI/CD Configuration                │   │
│  │    └── pipeline.yml      GitHub Actions workflow             │   │
│  │                                                               │   │
│  │  Dockerfile              Container definition                │   │
│  │  docker-compose.yml      Orchestration                       │   │
│  │  .dockerignore           Build exclusions                    │   │
│  │  README.md               Documentation                       │   │
│  │  DEVELOPMENT.md          Dev guide                           │   │
│  │                                                               │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                       │
│                    Git Hooks & Configuration                         │
│                    Branch: main                                      │
│                    Commits: Version controlled                       │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
                              ↓ (on push)
┌─────────────────────────────────────────────────────────────────────┐
│            GitHub Actions: Self-Hosted or Cloud Runner              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Environment Setup:                                                  │
│  - Runner OS: Ubuntu Latest                                         │
│  - Tools: Terraform, Python, Docker, AWS CLI                        │
│  - Memory: 7GB                                                       │
│  - Storage: 14GB                                                     │
│                                                                       │
│  Pipeline Stages:                                                    │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 1. CHECKOUT                                                  │   │
│  │    └─→ Clone repository                                      │   │
│  ├─────────────────────────────────────────────────────────────┤   │
│  │ 2. SETUP TOOLS                                               │   │
│  │    ├─→ Terraform 1.5.0                                       │   │
│  │    ├─→ Python 3.11                                           │   │
│  │    ├─→ Docker                                                │   │
│  │    └─→ AWS CLI                                               │   │
│  ├─────────────────────────────────────────────────────────────┤   │
│  │ 3. INFRASTRUCTURE (Terraform)                                │   │
│  │    ├─→ terraform init                                        │   │
│  │    ├─→ terraform validate                                    │   │
│  │    ├─→ terraform plan                                        │   │
│  │    └─→ terraform apply                                       │   │
│  ├─────────────────────────────────────────────────────────────┤   │
│  │ 4. DATA PREPARATION                                          │   │
│  │    ├─→ Create sample CSV                                     │   │
│  │    └─→ Upload to S3 raw/                                     │   │
│  ├─────────────────────────────────────────────────────────────┤   │
│  │ 5. APPLICATION                                               │   │
│  │    ├─→ Build Docker image                                    │   │
│  │    └─→ Run ETL container                                     │   │
│  ├─────────────────────────────────────────────────────────────┤   │
│  │ 6. VERIFICATION                                              │   │
│  │    ├─→ Check S3 output files                                 │   │
│  │    └─→ Verify transformation success                         │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                       │
│  Services in Workflow:                                               │
│  - LocalStack (Port 4566)                                            │
│            ↓                                                          │
│  Services Started Sequentially:                                      │
│  1. health check → 2. Terraform → 3. Docker build → 4. ETL run     │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────────┐
│     LocalStack: AWS Services Emulation (Port 4566)                  │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Service: S3 (Simple Storage Service)                               │
│                                                                       │
│  ┌──────────────────────────────────────────────────────────┐       │
│  │  Bucket: data-pipeline-bucket                            │       │
│  │  ├─ raw/                         (Input prefix)          │       │
│  │  │  ├─ sample.csv                                        │       │
│  │  │  └─ .gitkeep                                          │       │
│  │  ├─ processed/                   (Output prefix)         │       │
│  │  │  ├─ processed_data_*.csv       (ETL output)           │       │
│  │  │  └─ .gitkeep                                          │       │
│  │  └─ Configuration                                        │       │
│  │     ├─ Versioning: Enabled                               │       │
│  │     ├─ Public Access: Blocked                            │       │
│  │     └─ Region: us-east-1                                 │       │
│  │                                                           │       │
│  └──────────────────────────────────────────────────────────┘       │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
                            ↓ ↑
          (Read/Write Operations)
                            ↓ ↑
┌─────────────────────────────────────────────────────────────────────┐
│            ETL Application (Docker Container)                        │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Base Image: python:3.11-slim                                       │
│                                                                       │
│  Python Dependencies:                                                │
│  ├─ boto3 (1.28.85)     AWS SDK                                     │
│  ├─ pandas (2.0.3)      Data processing                             │
│  └─ botocore (1.31.85)  Boto3 core                                  │
│                                                                       │
│  Execution Steps:                                                    │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ EXTRACT PHASE                                                │   │
│  │ ├─→ Connect to LocalStack S3                                 │   │
│  │ ├─→ List CSV files in raw/                                   │   │
│  │ └─→ Read data into Pandas DataFrames                         │   │
│  ├─────────────────────────────────────────────────────────────┤   │
│  │ TRANSFORM PHASE                                              │   │
│  │ ├─→ Remove null values                                       │   │
│  │ ├─→ Add processed_timestamp column                           │   │
│  │ ├─→ Filter non-zero numeric values                           │   │
│  │ └─→ Add quality_check_passed flag                            │   │
│  ├─────────────────────────────────────────────────────────────┤   │
│  │ LOAD PHASE                                                   │   │
│  │ ├─→ Convert to CSV format                                    │   │
│  │ ├─→ Generate timestamp filename                              │   │
│  │ └─→ Upload to processed/ prefix                              │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                       │
│  Configuration (Environment Variables):                              │
│  ├─ AWS_ENDPOINT_URL                                                │
│  ├─ AWS_ACCESS_KEY_ID                                               │
│  ├─ AWS_SECRET_ACCESS_KEY                                           │
│  ├─ AWS_DEFAULT_REGION                                              │
│  ├─ S3_BUCKET_NAME                                                  │
│  ├─ S3_RAW_PREFIX                                                   │
│  └─ S3_PROCESSED_PREFIX                                             │
│                                                                       │
│  Logging:                                                            │
│  └─ All operations logged with timestamps and levels                │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

## Directory Tree Structure

```
Automated-datapipeline-infrastructure/
├── .github/
│   └── workflows/
│       └── pipeline.yml              # GitHub Actions CI/CD workflow
│
├── terraform/                         # Infrastructure as Code
│   ├── provider.tf                   # AWS provider configuration
│   ├── variables.tf                  # Input variables
│   ├── main.tf                       # S3 resources
│   └── outputs.tf                    # Output values
│
├── etl/                               # Python ETL Application
│   ├── etl.py                        # Main ETL script
│   └── requirements.txt              # Python dependencies
│
├── sample_data/                       # Test data
│   └── sample.csv                    # Sample input file
│
├── Dockerfile                        # Docker image definition
├── docker-compose.yml                # Local orchestration
├── .dockerignore                     # Docker build exclusions
├── .gitignore                        # Git exclusions
│
├── README.md                         # Complete documentation
├── DEVELOPMENT.md                    # Development guide
└── ARCHITECTURE.md                   # This file
```

## Data Flow Diagram

```
Input Data
    │
    ├─ File: raw/sample.csv
    │  Size: ~500 bytes
    │  Format: CSV
    │  Location: S3 bucket raw/ prefix
    │
    ↓
┌─────────────────────────────────┐
│    Extract from S3              │
│ boto3.get_object()              │
│ Pandas.read_csv()               │
│                                 │
│ Output:                         │
│ - DataFrame with 10 rows        │
│ - 5 columns: id, name, value,   │
│   email, department             │
└─────────────────────────────────┘
    │
    ↓
┌─────────────────────────────────┐
│    Transform Data               │
│                                 │
│ 1. dropna()                     │
│    Remove 0 rows                │
│                                 │
│ 2. Add timestamp column         │
│    processed_timestamp          │
│                                 │
│ 3. Filter value != 0            │
│    Remove 2 rows                │
│                                 │
│ 4. Add quality flag             │
│    quality_check_passed=True    │
│                                 │
│ Output:                         │
│ - DataFrame with 8 rows         │
│ - 7 columns                     │
└─────────────────────────────────┘
    │
    ↓
┌─────────────────────────────────┐
│    Load to S3                   │
│ to_csv()                        │
│ boto3.put_object()              │
│                                 │
│ Output file:                    │
│ processed/processed_data_       │
│ 20260311_143022.csv             │
│ Size: ~600 bytes                │
└─────────────────────────────────┘
    │
    ↓
Output Data
    ├─ File: processed/processed_data_*.csv
    │  Location: S3 bucket processed/ prefix
    │  Contains: Transformed data with 8 rows
    │  Status: Ready for downstream processing
    │
    └─ Success: ETL pipeline completed
```

## Infrastructure Provisioning Flow

```
Terraform Code
    │
    ├─ provider.tf
    │  └─ Configures AWS provider
    │     ├─ Access key: test
    │     ├─ Secret key: test
    │     ├─ Region: us-east-1
    │     └─ Endpoint: http://localstack:4566
    │
    ├─ variables.tf
    │  └─ Defines input variables
    │     ├─ aws_region
    │     ├─ s3_bucket_name
    │     ├─ localstack_endpoint_url
    │     └─ environment_tag
    │
    └─ main.tf
       └─ Defines resources
          ├─ aws_s3_bucket
          │  └─ Creates bucket
          ├─ aws_s3_bucket_versioning
          │  └─ Enables versioning
          ├─ aws_s3_object
          │  ├─ raw/.gitkeep
          │  └─ processed/.gitkeep
          └─ aws_s3_bucket_public_access_block
             └─ Secures bucket

                    ↓
                    
Terraform State
    ├─ .terraform/
    ├─ .terraform.lock.hcl
    ├─ tfplan
    └─ terraform.tfstate
    
                    ↓
                    
LocalStack S3 Bucket
    ├─ Name: data-pipeline-bucket
    ├─ Prefixes: raw/, processed/
    ├─ Versioning: Enabled
    └─ Public Access: Blocked
```

## CI/CD Pipeline Stages

```
GitHub Push Event
│
├─ Trigger: Push to main branch
├─ Event: push (or pull_request)
└─ Environment:
   ├─ OS: Ubuntu Latest
   ├─ Runners: Hosted
   └─ Services: LocalStack (port 4566)
│
↓
┌─────────────────────────────────────────────────┐
│ Stage 1: Repository Checkout                    │
│ - Checkout code at push commit                  │
│ - Duration: ~10s                                │
└─────────────────────────────────────────────────┘
│
↓
┌─────────────────────────────────────────────────┐
│ Stage 2: Tool Setup                             │
│ - Install Terraform 1.5.0                       │
│ - Install Python 3.11                           │
│ - Setup Docker buildx                           │
│ - Install AWS CLI v2                            │
│ - Duration: ~60s                                │
└─────────────────────────────────────────────────┘
│
↓
┌─────────────────────────────────────────────────┐
│ Stage 3: LocalStack Health Check                │
│ - Poll _localstack/health endpoint              │
│ - Max retries: 30                               │
│ - Interval: 2 seconds                           │
│ - Duration: 6-60s (until healthy)               │
└─────────────────────────────────────────────────┘
│
↓
┌─────────────────────────────────────────────────┐
│ Stage 4: Terraform Infrastructure               │
│ ├─ terraform init                               │
│ │  Duration: ~15s                               │
│ ├─ terraform validate                           │
│ │  Duration: ~5s                                │
│ ├─ terraform plan                               │
│ │  Duration: ~10s                               │
│ └─ terraform apply                              │
│    Duration: ~20s                               │
│ Total Duration: ~50s                            │
└─────────────────────────────────────────────────┘
│
↓
┌─────────────────────────────────────────────────┐
│ Stage 5: Data Preparation                       │
│ ├─ Create sample CSV file                       │
│ │  Duration: ~2s                                │
│ └─ Upload to S3 raw/ prefix                     │
│    Duration: ~5s                                │
│ Total Duration: ~7s                             │
└─────────────────────────────────────────────────┘
│
↓
┌─────────────────────────────────────────────────┐
│ Stage 6: Docker Build                           │
│ ├─ Build image: data-pipeline-etl:latest        │
│ ├─ Pull python:3.11-slim (~200MB)               │
│ ├─ Install dependencies (~50MB)                 │
│ ├─ Final image size: ~250MB                     │
│ └─ Duration: ~60s                               │
└─────────────────────────────────────────────────┘
│
↓
┌─────────────────────────────────────────────────┐
│ Stage 7: ETL Execution                          │
│ ├─ Container startup                            │
│ ├─ Extract from S3                              │
│ ├─ Transform data                               │
│ ├─ Load to S3                                   │
│ └─ Duration: ~10s                               │
└─────────────────────────────────────────────────┘
│
↓
┌─────────────────────────────────────────────────┐
│ Stage 8: Verification                           │
│ ├─ List S3 objects                              │
│ ├─ Check for output files                       │
│ ├─ Validate file count                          │
│ └─ Duration: ~5s                                │
└─────────────────────────────────────────────────┘
│
↓
┌─────────────────────────────────────────────────┐
│ Stage 9: Reporting                              │
│ ├─ Display Terraform outputs                    │
│ ├─ Show workflow summary                        │
│ └─ Duration: ~2s                                │
└─────────────────────────────────────────────────┘
│
↓
Workflow Complete
├─ Total Duration: ~200-250 seconds (~4 minutes)
├─ Status: Success or Failure
└─ Logs: Available in GitHub Actions tab
```

## Configuration Management

### Environment Variables

**GitHub Actions (CI/CD)**:
```yaml
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=test
AWS_SECRET_ACCESS_KEY=test
S3_BUCKET_NAME=data-pipeline-bucket
S3_RAW_PREFIX=raw/
S3_PROCESSED_PREFIX=processed/
LOCALSTACK_ENDPOINT=http://localstack:4566
```

**Docker Compose (Local Development)**:
```yaml
AWS_ENDPOINT_URL=http://localstack:4566
AWS_ACCESS_KEY_ID=test
AWS_SECRET_ACCESS_KEY=test
AWS_DEFAULT_REGION=us-east-1
S3_BUCKET_NAME=data-pipeline-bucket
S3_RAW_PREFIX=raw/
S3_PROCESSED_PREFIX=processed/
```

**Terraform Variables (terraform/variables.tf)**:
```hcl
aws_region = "us-east-1"
s3_bucket_name = "data-pipeline-bucket"
localstack_endpoint_url = "http://localstack:4566"
aws_access_key = "test"
aws_secret_key = "test"
environment_tag = "development"
project_name = "data-pipeline"
```

## File Dependencies

```
Dockerfile              (depends on)
├─ etl/requirements.txt
├─ etl/etl.py
└─ python:3.11-slim

docker-compose.yml      (depends on)
├─ Dockerfile
├─ terraform/
├─ localstack/localstack:latest
└─ hashicorp/terraform:latest

.github/workflows/pipeline.yml (depends on)
├─ terraform/
├─ Dockerfile
├─ etl/
├─ sample_data/
├─ hashicorp/setup-terraform
├─ actions/setup-python
└─ aws-cli

README.md               (documents)
├─ Project structure
├─ Setup instructions
├─ Architecture
└─ Troubleshooting

DEVELOPMENT.md          (provides)
├─ Quick start commands
├─ Debugging tips
├─ Environment variables
└─ Common issues
```

## Security Considerations

1. **Credentials**:
   - LocalStack uses dummy credentials (test/test)
   - No real AWS credentials required for local development
   - Terraform: skip_credentials_validation = true

2. **Access Control**:
   - S3 bucket: public access blocked
   - Docker: runs as non-root user (etl_user)
   - GitHub Actions: no secrets required

3. **Data Protection**:
   - S3 versioning enabled
   - No sensitive data in sample data
   - Credentials never logged

## Performance Metrics

- **Terraform provisioning**: ~20 seconds
- **Docker build**: ~60 seconds
- **ETL execution**: ~10 seconds
- **Total CI/CD duration**: ~4 minutes
- **Container image size**: ~250MB
- **LocalStack startup**: ~30 seconds

## Version Information

- **Terraform**: 1.5.0+
- **Python**: 3.11
- **Docker**: 20.10+
- **Docker Compose**: 2.0+
- **AWS CLI**: 2.0+
- **Boto3**: 1.28.85
- **Pandas**: 2.0.3
- **Ubuntu**: Latest (for GitHub Actions)

## Summary

This architecture demonstrates a complete, production-ready data pipeline infrastructure that:

✓ Uses Infrastructure as Code for reproducible provisioning
✓ Containerizes applications for consistency
✓ Automates the entire workflow with CI/CD
✓ Emulates AWS services locally for cost-free development
✓ Implements data transformation with Python
✓ Provides comprehensive logging and monitoring
✓ Includes documentation and development guides
✓ Follows DevOps best practices

The system is fully automated, version-controlled, and reproducible across environments.
