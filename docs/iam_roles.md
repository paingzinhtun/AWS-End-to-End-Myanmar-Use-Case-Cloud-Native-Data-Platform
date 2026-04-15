# IAM Role Design

## 1. Ingestion Role

Role name:
- `de-myanmar-ingestion-role`

Permissions:
- `s3:PutObject` on `raw/*`
- `s3:ListBucket` on the project bucket
- CloudWatch log write permissions

## 2. Glue ETL Role

Role name:
- `de-myanmar-glue-role`

Permissions:
- `s3:GetObject` on `raw/*`
- `s3:GetObject`, `s3:PutObject` on `processed/*` and `curated/*`
- `glue:GetDatabase`, `glue:GetTable`, `glue:CreateTable`, `glue:UpdateTable`
- CloudWatch log write permissions

## 3. Redshift Load Role

Role name:
- `de-myanmar-redshift-load-role`

Permissions:
- `s3:GetObject` on `curated/*`
- trust relationship for Redshift to assume the role

## 4. Orchestration Role

Role name:
- `de-myanmar-orchestrator-role`

Permissions:
- trigger Glue jobs
- read Glue job status
- read pipeline logs

## Security Principles

- roles are separated by responsibility instead of one shared admin role
- raw data write access is limited to ingestion paths
- warehouse loading reads only curated outputs
- metadata management is restricted to Glue ETL workloads
