# Terraform Deployment Layer

This folder contains the real AWS MVP infrastructure for the project.

## What It Creates

- an S3 data lake bucket
- standard lake prefixes for `raw`, `processed`, `curated`, `quarantine`, and operational folders
- a Glue Data Catalog database
- a Glue service role with S3 and catalog permissions
- an optional Redshift Serverless namespace and workgroup
- an optional Redshift load role for reading curated S3 data

## Why Redshift Is Optional

For a cost-conscious first deployment, start with:
- S3
- Glue Data Catalog
- IAM
- Athena or local verification

Then enable Redshift only when you are ready to demo the warehouse layer in AWS.

## Basic Commands

```powershell
terraform init
terraform plan -var-file="terraform.tfvars"
terraform apply -var-file="terraform.tfvars"
```

## Recommended MVP Sequence

1. Deploy S3 + Glue + IAM first.
2. Upload raw sample data to S3.
3. Upload Glue scripts to S3.
4. Create and run a real Glue job.
5. Validate processed and curated outputs.
6. Enable Redshift Serverless later if budget allows.
