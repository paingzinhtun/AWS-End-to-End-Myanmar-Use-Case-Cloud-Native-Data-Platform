# Myanmar Cloud-Native Data Platform Journey

This document captures the full journey of building and deploying the Myanmar Cloud-Native Data Platform, from local simulation to a real AWS MVP. It is written as a step-by-step engineering story so the project is easier to explain in interviews, presentations, and portfolio reviews.

## What This Project Is About

This project is a cloud-native data platform for a Myanmar retail and e-commerce business. It models customers, products, stores, orders, payments, order events, and inventory across Myanmar cities such as Yangon, Mandalay, Naypyidaw, Taunggyi, and Bago.

The project was built to answer a bigger portfolio question:

How do you show that you are ready for real data engineering work, not just notebook analysis or small ETL scripts?

The answer was to build a realistic, layered, AWS-oriented platform that shows:
- ingestion into a data lake
- batch transformation logic
- validation and quality checks
- dimensional modeling
- Glue-style ETL
- Data Catalog registration
- queryability in the cloud
- cost-aware architecture

## Why This Project Matters In The Portfolio

This capstone was designed as the final progression from three earlier projects:

1. Production-style ETL pipeline using Python and PostgreSQL
2. Batch data platform using Spark, Airflow, data lake, and warehouse
3. Real-time streaming system using Kafka and streaming analytics

This project reused lessons from all three:
- modular ETL structure
- batch platform layering
- event-oriented thinking
- dimensional modeling
- idempotent processing
- orchestration mindset

And then moved them into a cloud-native AWS architecture.

## The Big Goal

Build an AWS-style end-to-end data platform that:
- ingests Myanmar business data
- lands it in S3
- transforms it with Glue-style jobs
- organizes it into raw, processed, and curated zones
- registers metadata in the Glue Data Catalog
- supports analytics-ready fact and dimension tables
- enables cloud query access through Athena
- prepares for Redshift as a later stage

## Phase 1: Local Foundation

We started by building the project locally first.

### What We Built First

- project structure
- configs and utilities
- logging
- validation framework
- sample Myanmar retail data generator
- local ingestion to `data/raw`
- local processing to `data/processed`
- local curated fact and dimension outputs in `data/curated`
- Redshift schema SQL
- Airflow DAG
- tests
- architecture and cost documentation

### Why We Started Locally First

Starting locally made the design easier to validate before spending money in AWS. It also allowed the project to remain portfolio-friendly even without a cloud account.

### Local Layers

- `data/raw`: source-style landed data
- `data/processed`: cleaned and standardized Parquet
- `data/curated`: fact and dimension outputs
- `data/warehouse`: generated Redshift load plan

### What We Learned In The Local Phase

- how to separate ingestion, processing, and serving layers
- how to organize a data lake
- how to model facts and dimensions
- how to make ETL idempotent and partition-aware
- how to build a project that teaches both implementation and architecture

## Phase 2: Running The Local Pipeline

Once the codebase was in place, we ran the pipeline locally step by step.

### Step 1: Ingestion

We ran the ingestion job to generate Myanmar-focused sample datasets and land them in the raw layer.

This created datasets such as:
- customers
- products
- stores
- regions
- orders
- order_items
- payments
- inventory
- order_events

### Step 2: Raw To Processed

We ran the raw-to-processed transformation locally.

This step:
- standardized schema
- removed duplicates
- validated required fields
- wrote Parquet outputs
- created validation logs

### Step 3: Processed To Curated

We then ran the curated-layer transformation to produce:
- `dim_customer`
- `dim_product`
- `dim_store`
- `dim_date`
- `dim_region`
- `fact_orders`
- `fact_order_items`
- `fact_payments`
- `fact_inventory`

## Problem 1: Timezone Error In The Curated Build

When we first ran the curated build locally, it failed with a timezone-related pandas error:

- tz-aware and tz-naive timestamps were mixed while building `dim_date`

### Why It Happened

Different datasets were being parsed differently:
- some dates were timezone-aware
- others were timezone-naive

Pandas could not sort the mixed timestamp types together.

### How We Solved It

We patched the curated builder to normalize dates into plain date values before sorting and building the `dim_date` dimension.

### What This Teaches

- date and timestamp handling is a real engineering issue
- timezones are not a small detail in pipelines
- production-grade ETL often fails on data type alignment, not just logic

## Phase 3: Preparing The Real AWS MVP

After the local version worked, we started the real AWS version.

### Why We Did Not Jump Straight To Full AWS

We intentionally chose a cost-aware MVP instead of deploying everything at once.

The goal was:
- prove real cloud execution
- keep cost low
- reduce complexity
- make debugging manageable

### Terraform Foundation

We added Terraform for:
- S3 bucket
- bucket prefixes
- Glue Catalog database
- Glue IAM role
- optional Redshift Serverless scaffolding

This created the cloud foundation while keeping Redshift disabled initially.

## Problem 2: Missing Terraform Command

At first, Terraform could not be found in PowerShell.

### Why It Happened

Terraform was installed through `winget`, but it was not available on the shell `PATH`.

### How We Solved It

We located the executable and made sure Terraform was usable from the terminal, then proceeded from the `terraform/` folder instead of the project root.

### What This Teaches

- local environment setup matters
- cloud work often fails first because of tooling, not cloud logic

## Problem 3: Invalid AWS Credentials

The AWS CLI initially returned:
- `InvalidClientTokenId`

### Why It Happened

The configured AWS profile did not contain valid credentials.

### How We Solved It

We created a dedicated IAM user for the project, generated CLI credentials, and configured the AWS CLI profile.

### What This Teaches

- IAM and credentials are part of real data engineering
- cloud setup is part of the job, not separate from it

## Phase 4: Deploying The AWS Foundation

After credentials and Terraform were ready, we:

1. created `terraform.tfvars`
2. ran `terraform init`
3. ran `terraform plan`
4. reviewed the plan
5. applied the infrastructure

### What Was Created In AWS

- S3 bucket: `myanmar-cloud-data-platform-hp-2026-001`
- Glue database: `myanmar_retail_catalog`
- Glue service role
- standard lake prefixes:
  - `raw/`
  - `processed/`
  - `curated/`
  - `quarantine/`
  - `scripts/`
  - `athena-results/`
  - `tmp/`

## Phase 5: Uploading Real Data And Scripts To S3

Next, we synced:
- local raw data into the real S3 bucket
- Glue scripts into S3

This moved the project from local simulation to real S3-based execution.

## Problem 4: Local Scripts Were Not AWS-Ready

We noticed an important design mismatch:

- local Glue-style scripts referenced local modules and local filesystem assumptions
- real Glue jobs need S3 paths, Glue runtime objects, and explicit job arguments

### How We Solved It

We created separate AWS-native scripts:
- `glue_jobs/aws/raw_to_processed_s3_job.py`
- `glue_jobs/aws/processed_to_curated_s3_job.py`

This preserved the local simulation path while creating a clean real-AWS execution path.

### What This Teaches

- local code and cloud runtime code are related, but not identical
- separating environments cleanly is better than overloading one script for everything

## Phase 6: First Real AWS Glue Job

We created and ran the first real AWS Glue job for raw-to-processed.

## Problem 5: Glue Concurrency Error

The first run failed with:
- `ConcurrentRunsExceededException`

### Why It Happened

AWS Glue concurrency limits or existing in-flight runs blocked the job start.

### How We Solved It

We retried after checking the run state, and the job started successfully.

### What This Teaches

- cloud execution limits are real operational concerns
- not every failure is a code failure

## Problem 6: Job Succeeded But Produced No Output

The first Glue jobs showed `SUCCEEDED`, but no processed files appeared in S3 and no tables appeared in the catalog.

### Why It Happened

Two separate issues happened during this phase:

1. A Glue Studio visual/script setup was not actually pointing at the intended script
2. A later script job still pointed to an auto-managed Glue assets script instead of the exact uploaded S3 path

### How We Solved It

We stopped relying on Glue Studio for job definition and switched to a CLI-created Glue job using a JSON file:
- `myanmar-raw-to-processed-cli-job`

This guaranteed the job pointed to:
- `s3://myanmar-cloud-data-platform-hp-2026-001/scripts/glue_jobs/aws/raw_to_processed_s3_job.py`

### Result

The job then truly executed and produced processed Parquet outputs in S3.

### What This Teaches

- “Succeeded” does not always mean the right logic ran
- verifying outputs is more important than trusting UI status alone
- CLI-defined infrastructure is often more reliable than ad hoc console setup

## Phase 7: Registering Processed Tables

The raw-to-processed job wrote Parquet to S3, but the tables were not registered in Glue Catalog directly.

### Why It Happened

The current script wrote Parquet successfully but did not fully persist metadata registration logic in the way we expected.

### How We Solved It

We chose the most practical AWS-native solution:
- create a Glue crawler for the processed layer

Crawler:
- `myanmar-processed-crawler`

This discovered:
- customers
- products
- regions
- stores
- orders
- order_items
- payments
- inventory
- order_events

### What This Teaches

- there is often more than one valid AWS solution
- crawlers are a realistic way to register schema when speed and reliability matter

## Phase 8: Real AWS Curated Layer

Next, we created the second AWS-native Glue script:
- `processed_to_curated_s3_job.py`

This script:
- read processed Parquet from S3
- built dimensions and facts
- wrote curated outputs back to S3

Curated outputs included:
- `dim_customer`
- `dim_product`
- `dim_region`
- `dim_store`
- `dim_date`
- `fact_orders`
- `fact_order_items`
- `fact_payments`
- `fact_inventory`

This was the step that made the project feel like a real warehouse-ready data platform.

## Phase 9: Registering Curated Tables

After the curated outputs were written, we created another crawler:
- `myanmar-curated-crawler`

This registered the curated tables into `myanmar_retail_catalog`.

At this point the catalog included both:
- processed operational tables
- curated analytical tables

## Phase 10: Athena-Ready Query Layer

Once the curated tables existed in Glue Catalog, the next layer became Athena.

We prepared Athena demo queries for:
- order counts
- payment method analysis
- city/store distribution
- inventory health
- daily revenue

This became the low-cost query layer before Redshift.

### Why Athena Was Chosen Before Redshift

- cheaper
- faster to set up
- easier for first cloud validation
- enough to prove the curated model is queryable

## Final AWS MVP Outcome

By the end of the journey, the project had a real AWS MVP with:

- S3 bucket and data lake prefixes
- real raw data in S3
- real Glue ETL for processed layer
- real Glue ETL for curated layer
- real Glue crawlers
- real Glue Data Catalog tables
- Athena-ready curated analytics tables

This means the project successfully moved from:
- local design and simulation
to
- real cloud execution in AWS

## How The Project Works End To End

Here is the final end-to-end flow:

1. Source-style Myanmar retail data is generated
2. Data is landed into the raw S3 zone
3. A Glue job transforms raw CSV into processed Parquet
4. A crawler registers processed schema in Glue Catalog
5. A second Glue job builds curated fact and dimension tables
6. A second crawler registers curated schema in Glue Catalog
7. Athena queries the curated layer for analytics
8. Redshift remains an optional future phase

## Skills And Stack Used In This Journey

This project used both technical and architectural skills.

### Python

Used for:
- ingestion logic
- local ETL
- validation
- pipeline orchestration
- AWS Glue script authoring

### Pandas

Used in the local version for:
- cleaning
- validation
- local dimensional modeling

### PySpark

Used in the AWS Glue scripts for:
- distributed transformation
- reading from S3
- writing partitioned Parquet
- joining processed datasets into curated facts and dimensions

### AWS S3

Used for:
- raw zone
- processed zone
- curated zone
- script storage
- Athena query results

### AWS Glue

Used for:
- raw-to-processed ETL
- processed-to-curated ETL
- real cloud transformation execution

### Glue Crawlers

Used for:
- processed schema discovery
- curated schema discovery
- automated table registration

### Glue Data Catalog

Used for:
- table metadata
- partitioned dataset registration
- Athena queryability

### Athena

Used as:
- first cloud analytics query layer
- low-cost proof of usable curated data

### Terraform

Used for:
- S3 bucket deployment
- Glue database creation
- IAM role creation
- reproducible AWS foundation

### IAM

Used for:
- Glue role execution
- AWS CLI and Terraform access
- least-privilege learning mindset

### SQL

Used for:
- warehouse schema design
- analytics queries
- Athena demo queries

### Airflow

Used in the local design as:
- orchestration example
- workflow management pattern

## Key Engineering Lessons From This Journey

### 1. Build Locally First, Then Move To Cloud

This reduced cost and made the architecture easier to debug.

### 2. Separate Local Logic And AWS Runtime Logic

The AWS-native scripts needed different assumptions than the local code.

### 3. Verify Outputs, Not Just Status Messages

A job saying `SUCCEEDED` does not guarantee the correct script actually ran.

### 4. Expect Environment Problems

Real projects often hit:
- credentials issues
- tooling setup issues
- path issues
- service limits
- UI misconfiguration

### 5. Use Practical AWS Services

Crawlers were not the only possible solution, but they were the fastest and most realistic way to register tables reliably.

### 6. Cost-Aware Progression Matters

Athena before Redshift was the right order for this stage of the project.

## Best Way To Explain This Journey In An Interview

You can describe it like this:

"I built the project in two stages. First, I created a local simulation of an AWS-native Myanmar retail data platform to validate the architecture, transformations, and dimensional model. Then I deployed a real AWS MVP using Terraform, S3, Glue jobs, Glue crawlers, and Glue Data Catalog. I ran real ETL jobs in AWS to build processed and curated datasets in S3, registered them in the catalog, and prepared Athena as the first cloud query layer. Along the way, I solved issues with credentials, Terraform setup, Glue concurrency, incorrect Glue script execution, and metadata registration. That process gave me both the architecture story and the operational troubleshooting story."

## Supporting Files

Main project overview:
- [README.md](C:/Users/HP/Desktop/AWS_ONE/README.md)

AWS deployment docs:
- [docs/aws_mvp_deployment_plan.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_mvp_deployment_plan.md)
- [docs/aws_runbook.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_runbook.md)
- [docs/aws_mvp_results.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_mvp_results.md)

AWS Glue job guides:
- [docs/aws_glue_job_guide.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_glue_job_guide.md)
- [docs/aws_curated_job_guide.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_curated_job_guide.md)

Athena demo queries:
- [sql/analytics/002_athena_demo_queries.sql](C:/Users/HP/Desktop/AWS_ONE/sql/analytics/002_athena_demo_queries.sql)

## Final Reflection

This project is not only about building a data platform. It is also about demonstrating engineering maturity:
- designing before deploying
- building incrementally
- troubleshooting real cloud issues
- choosing cost-aware solutions
- turning data into analytics-ready business models

That is what makes this project a strong final data engineering capstone.
