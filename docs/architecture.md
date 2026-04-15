# Architecture Notes

## Business Context

The platform models a Myanmar multi-city commerce business operating in:
- Yangon
- Mandalay
- Naypyidaw
- Taunggyi
- Bago

Supported payment methods:
- KBZPay
- Wave Pay
- AYA Pay
- Cash on Delivery

Currency:
- MMK

## End-to-End Flow

1. Source datasets are generated or landed through batch ingestion.
2. Optional event-style order status changes are micro-batched into raw event storage.
3. Raw objects land in S3-style partitions by ingest date.
4. Glue-style PySpark jobs validate, standardize, and deduplicate the data.
5. Processed datasets are transformed into dimensions and facts in curated storage.
6. Redshift consumes curated outputs for analytics.
7. Airflow or a local scheduler coordinates the steps.

## Lakehouse Layering

- Raw: immutable, source-aligned, replayable
- Processed: schema-standardized and quality-checked
- Curated: analytics-ready star schema data

## Incremental Strategy

- ingestion adds new partitions using `source_batch_id`
- processed jobs operate by `partition_date`
- curated facts are rewritten only for impacted business dates
- a watermark file tracks latest successful partition

## Data Quality Strategy

Validation rules cover:
- missing primary keys
- invalid timestamps
- duplicate business keys
- negative quantities or amounts
- invalid customer, product, or store references

Invalid rows are routed to a quarantine path for inspection.
