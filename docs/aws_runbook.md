# AWS Runbook

This runbook explains how to move from the local project to the first real AWS deployment.

## Prerequisites

- AWS account
- AWS CLI installed
- Terraform installed
- a configured AWS CLI profile

## Step 1: Configure AWS CLI

```powershell
aws configure --profile default
aws sts get-caller-identity --profile default
```

## Step 2: Prepare Terraform Variables

Copy `terraform/terraform.tfvars.example` to `terraform/terraform.tfvars` and set:
- a unique bucket name
- your AWS region
- whether Redshift Serverless is enabled

## Step 3: Deploy Foundation Infrastructure

```powershell
cd terraform
terraform init
terraform plan -var-file="terraform.tfvars"
terraform apply -var-file="terraform.tfvars"
```

## Step 4: Upload Local Raw Data To S3

After deployment, upload local raw sample files:

```powershell
aws s3 sync ..\data\raw s3://YOUR-BUCKET/raw --profile default
```

## Step 5: Upload Glue Scripts

```powershell
aws s3 sync ..\glue_jobs s3://YOUR-BUCKET/scripts/glue_jobs --profile default
```

## Step 6: Create A Real Glue Job

Use:
- script location in `s3://YOUR-BUCKET/scripts/glue_jobs/...`
- Glue IAM role output from Terraform
- Glue version 4.0 or later

## Step 7: Verify Outputs

Check S3:
- `processed/`
- `curated/`

Check Glue:
- job run status
- tables and partitions in the Data Catalog

## Step 8: Optional Redshift Phase

If Redshift Serverless is enabled:
- create warehouse tables from the SQL in `sql/redshift_schema`
- run `COPY` from curated S3 outputs

## Cleanup Reminder

If you are testing only for portfolio screenshots or a small demo:
- delete unused Glue jobs
- disable or destroy Redshift resources when done
- destroy all Terraform-managed resources if you do not need them running
