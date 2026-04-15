# Real AWS MVP Deployment Plan

This document defines the first real AWS deployment for the Myanmar Cloud-Native Data Platform. The goal is to move from local simulation to real cloud execution without creating unnecessary cost or operational complexity.

## MVP Goal

Deploy the smallest real AWS version that still proves cloud execution.

## Recommended MVP Scope

Include:
- Amazon S3
- AWS Glue Data Catalog
- IAM roles
- Glue job scripts
- one real raw-to-processed Glue job

Delay until phase 2:
- Redshift Serverless
- multiple Glue workflows
- Athena integration
- CloudWatch dashboards
- Terraform modules split by domain

## Why This Scope Is Better

- lower cost
- easier debugging
- faster first success
- still strong enough for portfolio screenshots and interview discussion

## Deployment Phases

### Phase A: Foundation

Create:
- one S3 bucket for the lake
- prefix structure for `raw`, `processed`, `curated`, `quarantine`, `scripts`
- one Glue Catalog database
- one Glue execution role

Success criteria:
- bucket exists
- Glue database exists
- IAM role exists

### Phase B: Data and Script Upload

Upload:
- raw sample CSV files from the local project
- Glue scripts into the bucket's `scripts/` prefix

Success criteria:
- raw data visible in S3
- Glue scripts accessible from S3

### Phase C: First Real Glue Job

Run:
- one `raw_to_processed` Glue job against S3 raw input

Success criteria:
- Parquet outputs appear under `processed/`
- job succeeds in Glue

### Phase D: Curated Layer

Run:
- one curated Glue job to build dimensions and facts

Success criteria:
- outputs appear under `curated/`
- partitions are visible in metadata

### Phase E: Warehouse

Optional:
- enable Redshift Serverless
- connect Redshift to curated S3 data
- run `COPY` into analytics tables

Success criteria:
- at least one fact and one dimension table loaded in Redshift

## Cost-Conscious Recommendations

- use a tiny dataset first
- keep Redshift disabled during the first deployment
- avoid long-running services you are not actively testing
- destroy unused resources after demos
- prefer one bucket and one Glue database in `dev`

## What Changes From The Local Version

Local:
- files stored in `data/`
- metadata simulated in `logs/`
- Redshift loading generated as SQL only

Real AWS:
- files stored in real S3
- metadata stored in Glue Data Catalog
- ETL executed by AWS Glue
- warehouse loaded into Redshift Serverless or a Redshift cluster

## What We Will Build Next In This Repo

1. Terraform foundation
2. AWS config example
3. deployment runbook
4. upload scripts for data and Glue code
5. real Glue job definitions
