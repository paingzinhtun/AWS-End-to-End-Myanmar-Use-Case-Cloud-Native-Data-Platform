# Cost Optimization Notes

This project intentionally demonstrates practical cost awareness rather than maximum service usage.

## Main Decisions

- Raw data is stored once and treated as replayable source-of-truth storage.
- Processed and curated layers use Parquet to reduce scan size versus CSV.
- Partitioning is based on ingest date or business date so downstream jobs avoid broad scans.
- Curated data is loaded into Redshift from already-modeled datasets, which keeps warehouse compute focused on analytics instead of heavy cleansing.
- Streaming is represented as S3 micro-batches, which is a strong portfolio tradeoff when showing streaming awareness without forcing always-on infrastructure cost.

## What This Signals in Interviews

- You understand storage format economics.
- You understand why partition pruning matters.
- You know that full refreshes are expensive and operationally risky.
- You can explain why "more AWS services" is not automatically better architecture.
