# AWS Curated Upload Commands

Use these commands from the project root.

## Upload Curated AWS Glue Script

```powershell
aws s3 cp .\glue_jobs\aws\processed_to_curated_s3_job.py s3://myanmar-cloud-data-platform-hp-2026-001/scripts/glue_jobs/aws/processed_to_curated_s3_job.py --profile default
```

## Verify Upload

```powershell
aws s3 ls s3://myanmar-cloud-data-platform-hp-2026-001/scripts/glue_jobs/aws/ --recursive --profile default
```
