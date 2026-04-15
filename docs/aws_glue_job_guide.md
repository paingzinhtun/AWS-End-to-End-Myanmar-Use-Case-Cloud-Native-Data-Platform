# AWS Glue Job Guide

This guide explains how to run the first real AWS Glue job for the Myanmar Cloud-Native Data Platform.

## Why We Added A Separate AWS Script

The local pipeline scripts were built for local folders and local Python modules. Real AWS Glue jobs need:
- S3 paths instead of local paths
- Spark/Glue runtime objects
- job arguments
- Glue Catalog integration

To keep the project clean, the local simulation and the real AWS version are separated.

## First Real AWS Job

Script:
- `glue_jobs/aws/raw_to_processed_s3_job.py`

Purpose:
- reads raw CSV data from S3
- standardizes and validates datasets
- writes partitioned Parquet to `processed/`
- updates Glue Data Catalog metadata

## Job Arguments

Use these arguments when creating the Glue job:

```text
--bucket_name=myanmar-cloud-data-platform-hp-2026-001
--partition_date=2026-04-15
--catalog_database=myanmar_retail_catalog
```

## Recommended Glue Job Settings

- Glue version: `4.0`
- Language: `Python`
- Worker type: `G.1X`
- Number of workers: `2`
- IAM role: Terraform output Glue role

## Script Location In S3

Upload the AWS-native script to:

```text
s3://myanmar-cloud-data-platform-hp-2026-001/scripts/glue_jobs/aws/raw_to_processed_s3_job.py
```

## Expected Output

After the job succeeds, you should see:
- `s3://.../processed/customers/...`
- `s3://.../processed/orders/...`
- other processed datasets in Parquet

You should also see catalog tables in:
- Glue Data Catalog database: `myanmar_retail_catalog`

## What Comes After This

Once the first real Glue job works:
1. add a real curated Glue job
2. validate outputs in S3
3. optionally add Athena or Redshift
