# Learning Guide

This guide explains how different audiences can learn from the project.

## If You Are Learning Data Engineering

Focus on these ideas first:

### 1. Layered Storage

Understand why the project separates:
- raw
- processed
- curated

This is one of the most important concepts in modern data engineering.

### 2. Data Quality

Study how validation is handled before data reaches analytics layers.

Important lessons:
- bad source data is normal
- validation should happen inside the pipeline
- clean dashboards depend on clean upstream data

### 3. Dimensional Modeling

Look at how:
- dimensions describe entities
- facts describe business events and measures

This helps you understand how engineering choices support analytics.

### 4. Cloud Translation

Notice how the project moves from:
- local filesystem simulation
to
- real S3
- real Glue
- real crawlers
- real Data Catalog

This is a powerful lesson in how cloud systems are designed incrementally.

## If You Already Work In Data

Focus on:
- partitioning strategy
- Parquet usage
- Glue job boundaries
- metadata registration choices
- cost-aware AWS progression
- why Athena comes before Redshift in the MVP

## If You Work In AI Or Platform Engineering

This project is useful because it creates a clean foundation for:
- BI analytics
- feature generation
- offline training datasets
- business event modeling
- future AI-ready data products

The curated layer is especially important because it represents structured, business-ready data that can feed downstream intelligent systems.

## Best Order To Study The Repo

1. Read [README.md](C:/Users/HP/Desktop/AWS_ONE/README.md)
2. Read [docs/architecture.md](C:/Users/HP/Desktop/AWS_ONE/docs/architecture.md)
3. Read [docs/project_journey.md](C:/Users/HP/Desktop/AWS_ONE/docs/project_journey.md)
4. Review [docs/showcase_storyline.md](C:/Users/HP/Desktop/AWS_ONE/docs/showcase_storyline.md)
5. Inspect local ingestion and transformation code
6. Review AWS Glue scripts
7. Review SQL and Athena queries

## What You Should Be Able To Explain After Studying This Project

- why raw, processed, and curated layers exist
- how Glue jobs differ from crawlers
- why partitioning and Parquet matter
- how dimensional models support analytics
- how to move from local architecture to real AWS execution
- how to troubleshoot real cloud pipeline issues
