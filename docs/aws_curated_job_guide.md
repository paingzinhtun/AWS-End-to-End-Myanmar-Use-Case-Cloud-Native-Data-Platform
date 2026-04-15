# AWS Curated Glue Job Guide

This guide explains how to run the real AWS curated-layer Glue job.

## Script

- `glue_jobs/aws/processed_to_curated_s3_job.py`

## Purpose

This job reads processed Parquet datasets from S3 and builds analytics-ready curated outputs:
- `dim_customer`
- `dim_product`
- `dim_region`
- `dim_store`
- `dim_date`
- `fact_orders`
- `fact_order_items`
- `fact_payments`
- `fact_inventory`

## Inputs

Reads from:

```text
s3://<bucket>/processed/<dataset>/partition_date=YYYY-MM-DD/
```

## Outputs

Writes to:

```text
s3://<bucket>/curated/
```

Partitioning:
- dimensions by `load_date`
- `fact_orders` and `fact_order_items` by `order_date`
- `fact_payments` by `payment_date`
- `fact_inventory` by `snapshot_date`

## Job Arguments

```text
--bucket_name=myanmar-cloud-data-platform-hp-2026-001
--partition_date=2026-04-15
```

## Recommended Job Settings

- Glue version: `4.0`
- Worker type: `G.1X`
- Number of workers: `2`
- Job type: `Spark`
- Job mode: `SCRIPT`

## After The Job Runs

1. Verify curated S3 outputs
2. Run a crawler for `s3://<bucket>/curated/`
3. Register curated tables in Glue Catalog
4. Query with Athena or prepare Redshift loading
