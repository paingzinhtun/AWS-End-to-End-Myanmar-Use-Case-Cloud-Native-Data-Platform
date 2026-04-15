# AWS Upload Commands

Use these commands from the project root.

## Upload Raw Data

```powershell
aws s3 sync .\data\raw s3://myanmar-cloud-data-platform-hp-2026-001/raw --profile default
```

## Upload Only Real AWS Glue Scripts

```powershell
aws s3 cp .\glue_jobs\aws\raw_to_processed_s3_job.py s3://myanmar-cloud-data-platform-hp-2026-001/scripts/glue_jobs/aws/raw_to_processed_s3_job.py --profile default
```

## Avoid Uploading `__pycache__`

If you use sync on code folders, prefer:

```powershell
aws s3 sync .\glue_jobs s3://myanmar-cloud-data-platform-hp-2026-001/scripts/glue_jobs --exclude "__pycache__/*" --exclude "*.pyc" --profile default
```
