# Myanmar Cloud-Native Data Platform (AWS End-to-End)

This project is a portfolio-grade, cloud-native data engineering platform built around a Myanmar retail and e-commerce business context. It is designed to show how raw operational data can be ingested, validated, transformed, modeled, cataloged, and prepared for analytics in an AWS-style architecture.

It is the final capstone in a four-project progression:
- Project 1 taught production-style ETL with Python and PostgreSQL
- Project 2 taught batch platform design with Spark, Airflow, data lake, and warehouse layers
- Project 3 taught event-driven and real-time thinking with Kafka and streaming analytics
- This project combines those ideas and moves them into an AWS-native design with S3, Glue, Glue Data Catalog, Redshift, IAM, partitioning, incremental thinking, and orchestration

This is not a beginner AWS demo. It is meant to feel like a realistic production-oriented data platform that a data engineer could discuss in interviews.

## Documentation Map

Use this section as the main navigation guide for the project.

### Start Here

- [README.md](C:/Users/HP/Desktop/AWS_ONE/README.md)
  Main project overview, architecture summary, AWS MVP summary, and presentation guidance.
- [docs/README.md](C:/Users/HP/Desktop/AWS_ONE/docs/README.md)
  Documentation index for readers who want a guided path through the repo.
- [docs/project_journey.md](C:/Users/HP/Desktop/AWS_ONE/docs/project_journey.md)
  Full step-by-step story of how the project was built, deployed, debugged, and completed.

### Architecture And Design

- [docs/architecture.md](C:/Users/HP/Desktop/AWS_ONE/docs/architecture.md)
  Business context, end-to-end flow, lakehouse layering, incremental strategy, and data quality approach.
- [docs/architecture_diagram.md](C:/Users/HP/Desktop/AWS_ONE/docs/architecture_diagram.md)
  Text-based architecture diagram for quick review and presentation use.
- [docs/cost_optimization.md](C:/Users/HP/Desktop/AWS_ONE/docs/cost_optimization.md)
  Cost-aware design choices such as Parquet, partitioning, and staged AWS rollout.
- [docs/iam_roles.md](C:/Users/HP/Desktop/AWS_ONE/docs/iam_roles.md)
  IAM role separation and least-privilege design.

### AWS Deployment

- [docs/aws_mvp_deployment_plan.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_mvp_deployment_plan.md)
  Real AWS MVP scope, rollout phases, and cost-aware deployment plan.
- [docs/aws_runbook.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_runbook.md)
  Practical deployment steps from AWS CLI setup to Glue and S3 execution.
- [docs/aws_mvp_results.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_mvp_results.md)
  Summary of what was actually completed and verified in AWS.
- [terraform/README.md](C:/Users/HP/Desktop/AWS_ONE/terraform/README.md)
  Terraform deployment layer and infrastructure notes.

### AWS Glue Execution

- [docs/aws_glue_job_guide.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_glue_job_guide.md)
  Real AWS raw-to-processed Glue job guide.
- [docs/aws_curated_job_guide.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_curated_job_guide.md)
  Real AWS processed-to-curated Glue job guide.
- [docs/aws_upload_commands.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_upload_commands.md)
  Upload commands for raw data and AWS Glue scripts.
- [docs/aws_curated_upload_commands.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_curated_upload_commands.md)
  Upload commands for the AWS curated Glue script.

### Learning And Showcase

- [docs/learning_guide.md](C:/Users/HP/Desktop/AWS_ONE/docs/learning_guide.md)
  How learners, data engineers, and AI/data teams can study the project.
- [docs/showcase_storyline.md](C:/Users/HP/Desktop/AWS_ONE/docs/showcase_storyline.md)
  Best storyline and structure for presenting the project impactfully.
- [docs/presentation_pitches.md](C:/Users/HP/Desktop/AWS_ONE/docs/presentation_pitches.md)
  Ready-to-use 30-second, 60-second, and 2-minute project pitches.

### Analytics And Warehouse

- [sql/redshift_schema/001_create_star_schema.sql](C:/Users/HP/Desktop/AWS_ONE/sql/redshift_schema/001_create_star_schema.sql)
  Redshift warehouse star schema DDL.
- [sql/analytics/001_business_kpis.sql](C:/Users/HP/Desktop/AWS_ONE/sql/analytics/001_business_kpis.sql)
  Business KPI queries for warehouse-style analytics.
- [sql/analytics/002_athena_demo_queries.sql](C:/Users/HP/Desktop/AWS_ONE/sql/analytics/002_athena_demo_queries.sql)
  Athena demo queries for the real AWS MVP.

## Who This Project Is For

This project was intentionally written for multiple audiences.

- For data engineering learners:
  it shows how to go from source data to a layered lakehouse-style platform with validation, dimensional modeling, and cloud deployment thinking.
- For data engineers and analytics engineers:
  it shows system design tradeoffs, partitioning, Parquet, Glue ETL, metadata registration, and a practical AWS MVP path.
- For data and AI professionals:
  it shows how to create a reliable curated data foundation that can support analytics, BI, and future downstream intelligent systems.

## The Storyline

This project is strongest when understood as a two-part story:

1. Build the full platform locally first to validate architecture, transformations, and data modeling.
2. Move the validated design into a real AWS MVP using S3, Glue, crawlers, and Glue Data Catalog.

That is what makes the project more credible than a simple AWS demo. It proves both:
- design maturity
- real cloud execution

## What You Will Find In This Repository

This repository is organized to make the project easy to understand from both a learning and portfolio perspective.

- `src/`
  Local ingestion, transformation, validation, warehouse planning, and utility code.
- `glue_jobs/`
  Glue-style jobs for both local simulation and real AWS execution.
- `airflow/`
  DAG example for orchestration and workflow structure.
- `sql/`
  Redshift schema SQL and Athena / analytics demo queries.
- `docs/`
  Architecture, journey, AWS deployment, learning, and presentation documentation.
- `terraform/`
  Real AWS infrastructure layer for the MVP deployment.
- `configs/`
  Local and AWS-oriented configuration examples.
- `tests/`
  Basic test coverage for important project components.
- `data/`
  Local simulation outputs only. This folder is not meant to be committed with generated artifacts.

## How To Read This Repo

If you are new to the project, use this order:

1. Read this `README.md`
2. Read [docs/architecture.md](C:/Users/HP/Desktop/AWS_ONE/docs/architecture.md)
3. Read [docs/project_journey.md](C:/Users/HP/Desktop/AWS_ONE/docs/project_journey.md)
4. Read [docs/aws_mvp_results.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_mvp_results.md)
5. Review [sql/analytics/002_athena_demo_queries.sql](C:/Users/HP/Desktop/AWS_ONE/sql/analytics/002_athena_demo_queries.sql)
6. Review the local code in `src/` and the AWS Glue jobs in `glue_jobs/aws/`

## What This Project Is About

The platform models a Myanmar commerce business operating across cities such as Yangon, Mandalay, Naypyidaw, Taunggyi, and Bago. The business sells products through stores and digital channels, receives orders, records payments through methods like KBZPay and Wave Pay, and tracks inventory across locations.

The goal of the platform is to:
- ingest raw business data
- land it in an S3-style data lake
- clean and standardize it with Glue-style ETL
- organize it into analytics-ready star schema tables
- prepare it for Amazon Redshift
- support business reporting and decision-making

The project is also a teaching project. It helps a data engineering aspirant understand how cloud data platforms are designed, why different storage layers exist, how data quality fits into pipelines, and how warehouse modeling connects engineering work to analytics outcomes.

## What This Project Demonstrates

- cloud-native architecture thinking
- medallion-style lake design using `raw`, `processed`, and `curated` zones
- AWS Glue-style ETL using Python and PySpark patterns
- Redshift-ready dimensional modeling
- metadata and catalog thinking
- IAM role separation and least-privilege mindset
- partitioning, Parquet, and incremental processing for cost awareness
- orchestration with Airflow and local pipeline simulation

## How This Project Connects to the Previous 3 Projects

### Reused From Project 1: Production ETL Pipeline

- Python package structure
- validation mindset
- idempotent processing concepts
- warehouse modeling discipline

### Reused From Project 2: Batch Data Platform

- data lake layering
- Spark transformation thinking
- orchestration flow design
- warehouse-serving mindset

### Reused From Project 3: Streaming System

- event-style ingestion thinking
- micro-batch design ideas
- handling duplicates and late-arriving behavior conceptually

### New In This Project

- AWS-style storage design with S3 conventions
- Glue-style ETL jobs and Data Catalog thinking
- Redshift load planning
- IAM role design
- stronger cost-awareness and cloud service boundaries

## Architecture Overview

```mermaid
flowchart LR
    A[Myanmar Retail Source Data\ncustomers, products, stores, orders, payments, inventory, events] --> B[Ingestion Layer\nPython batch + event simulation]
    B --> C[S3 Raw Zone\npartitioned by ingest date and batch id]
    C --> D[Glue-Style ETL\nclean, validate, standardize]
    D --> E[S3 Processed Zone\nconformed Parquet datasets]
    E --> F[Curated Modeling Job\nfacts + dimensions]
    F --> G[S3 Curated Zone\nanalytics-ready star schema]
    C --> H[Glue Data Catalog]
    E --> H
    G --> I[Amazon Redshift]
    I --> J[Analytics SQL / BI]
    K[Airflow / Local Orchestration] --> B
    K --> D
    K --> F
    K --> I
    L[IAM Roles] --> C
    L --> D
    L --> H
    L --> I
```

## End-to-End Flow In Simple Terms

This is how the project works from start to finish:

1. Source-style business data is generated for customers, products, stores, orders, payments, inventory, and order events.
2. The ingestion layer lands that data into the `raw` zone using partitioned folder paths, similar to how files would land in Amazon S3.
3. A Glue-style job reads the raw files, checks quality, standardizes columns and types, removes duplicates, and writes clean Parquet outputs into the `processed` zone.
4. A curated job reads the processed data and builds dimension and fact tables for analytics.
5. A catalog registration step snapshots metadata to simulate Glue Data Catalog behavior.
6. A Redshift load planning step creates `COPY` SQL so the curated data can be loaded into warehouse tables.
7. Airflow or a local pipeline runner orchestrates the full flow.

In short:
- `raw` stores source data
- `processed` stores cleaned data
- `curated` stores business-ready analytics data
- `warehouse` stores Redshift loading plans

## S3 Data Lake Design

AWS-style bucket convention:
- `s3://myanmar-retail-lake-dev/raw/...`
- `s3://myanmar-retail-lake-dev/processed/...`
- `s3://myanmar-retail-lake-dev/curated/...`

Local simulation uses:
- `data/raw/...`
- `data/processed/...`
- `data/curated/...`

### Raw Zone

The raw zone keeps source fidelity. Data here is close to how it first arrived and is preserved for replayability, auditability, and debugging.

Example layout:

```text
raw/
  customers/ingest_date=YYYY-MM-DD/source_batch_id=...
  products/ingest_date=YYYY-MM-DD/source_batch_id=...
  stores/ingest_date=YYYY-MM-DD/source_batch_id=...
  orders/ingest_date=YYYY-MM-DD/source_batch_id=...
  order_items/ingest_date=YYYY-MM-DD/source_batch_id=...
  payments/ingest_date=YYYY-MM-DD/source_batch_id=...
  inventory/ingest_date=YYYY-MM-DD/source_batch_id=...
  order_events/ingest_date=YYYY-MM-DD/source_batch_id=...
```

Why this matters:
- `ingest_date` supports partition pruning and batch-based processing
- `source_batch_id` supports replay and auditing
- raw data should usually be immutable

### Processed Zone

The processed zone stores clean, standardized, validated datasets in Parquet format.

Example layout:

```text
processed/
  customers/partition_date=YYYY-MM-DD/
  products/partition_date=YYYY-MM-DD/
  regions/partition_date=YYYY-MM-DD/
  stores/partition_date=YYYY-MM-DD/
  orders/partition_date=YYYY-MM-DD/
  order_items/partition_date=YYYY-MM-DD/
  payments/partition_date=YYYY-MM-DD/
  inventory/partition_date=YYYY-MM-DD/
  order_events/partition_date=YYYY-MM-DD/
```

Why this matters:
- standardization happens before business modeling
- data quality issues can be quarantined
- Parquet reduces storage and scan costs

### Curated Zone

The curated zone stores business-facing dimensional models and facts.

Example layout:

```text
curated/
  dim_customer/load_date=YYYY-MM-DD/
  dim_product/load_date=YYYY-MM-DD/
  dim_store/load_date=YYYY-MM-DD/
  dim_date/load_date=YYYY-MM-DD/
  dim_region/load_date=YYYY-MM-DD/
  fact_orders/order_date=YYYY-MM-DD/
  fact_order_items/order_date=YYYY-MM-DD/
  fact_payments/payment_date=YYYY-MM-DD/
  fact_inventory/snapshot_date=YYYY-MM-DD/
```

Why this matters:
- curated data is optimized for analytics, not source capture
- business users and BI tools should consume this layer
- Redshift loads should come from this layer, not from raw files

## Data Model

This project uses a star schema to make analytics simple and performant.

### Dimensions

- `dim_customer`: customer attributes such as customer id, name, city, signup date, loyalty tier
- `dim_product`: product details such as category, brand, seller, and unit price
- `dim_store`: store and city information
- `dim_date`: calendar attributes for reporting
- `dim_region`: region and city hierarchy

### Facts

- `fact_orders`: order-level metrics such as gross amount, discounts, net amount, order status, and payment method
- `fact_order_items`: line-level item detail for product analysis
- `fact_payments`: payment transactions and payment method mix
- `fact_inventory`: stock snapshot and reorder analysis

### Why This Model Matters

This model teaches an aspirant how to separate descriptive attributes from business events:
- dimensions answer “who, what, where, when”
- facts answer “how much, how many, how often”

It also teaches why warehouse modeling is not the same as storing raw data. Analytical models are intentionally designed for business questions.

## Folder-By-Folder Explanation

### `airflow/`

Contains the Airflow DAG that orchestrates the pipeline steps.

What you learn:
- how modern data pipelines are scheduled
- how dependencies between ingestion, transformation, and loading are defined
- how orchestration is separate from transformation logic

Key file:
- [airflow/myanmar_cloud_platform_dag.py](C:/Users/HP/Desktop/AWS_ONE/airflow/myanmar_cloud_platform_dag.py)

### `configs/`

Contains project configuration such as storage prefixes, dataset names, warehouse settings, and processing behavior.

What you learn:
- why configuration should be externalized from code
- how production pipelines avoid hard-coding environment details

Key file:
- [configs/base_config.yaml](C:/Users/HP/Desktop/AWS_ONE/configs/base_config.yaml)

### `data/`

Stores the local simulation of the AWS data platform.

Subfolders:
- `raw/`: landed source-style data
- `processed/`: cleaned Parquet data
- `curated/`: star schema outputs
- `warehouse/`: generated Redshift loading plans
- `state/`: watermark files for incremental logic
- `quarantine/`: invalid data if quality rules fail

What you learn:
- how object storage is organized by layer and partition
- why each zone serves a different purpose

### `docs/`

Contains architecture, IAM, and cost optimization documentation.

What you learn:
- good data engineering is not just code
- system design, security, and cost decisions are part of the job

Key files:
- [docs/architecture.md](C:/Users/HP/Desktop/AWS_ONE/docs/architecture.md)
- [docs/architecture_diagram.md](C:/Users/HP/Desktop/AWS_ONE/docs/architecture_diagram.md)
- [docs/cost_optimization.md](C:/Users/HP/Desktop/AWS_ONE/docs/cost_optimization.md)
- [docs/iam_roles.md](C:/Users/HP/Desktop/AWS_ONE/docs/iam_roles.md)

### `glue_jobs/`

Contains Glue-style transformation jobs.

What you learn:
- how ETL is split into stages
- how raw-to-processed is different from processed-to-curated
- how cloud jobs are often modular and responsibility-focused

Key files:
- [glue_jobs/raw_to_processed_job.py](C:/Users/HP/Desktop/AWS_ONE/glue_jobs/raw_to_processed_job.py)
- [glue_jobs/processed_to_curated_job.py](C:/Users/HP/Desktop/AWS_ONE/glue_jobs/processed_to_curated_job.py)
- [glue_jobs/catalog_register_job.py](C:/Users/HP/Desktop/AWS_ONE/glue_jobs/catalog_register_job.py)
- [glue_jobs/aws_glue_curated_job.py](C:/Users/HP/Desktop/AWS_ONE/glue_jobs/aws_glue_curated_job.py)

### `logs/`

Stores runtime logs and validation outputs.

What you learn:
- data platforms need observability
- logs and validation reports are part of operations, not an afterthought

### `sql/`

Contains SQL related to Redshift schema creation and analytics queries.

Subfolders:
- `redshift_schema/`: DDL for warehouse tables
- `analytics/`: business queries and KPI analysis

What you learn:
- data engineers need strong SQL, not just Python
- warehouse design and analytics access are tightly connected

Key files:
- [sql/redshift_schema/001_create_star_schema.sql](C:/Users/HP/Desktop/AWS_ONE/sql/redshift_schema/001_create_star_schema.sql)
- [sql/analytics/001_business_kpis.sql](C:/Users/HP/Desktop/AWS_ONE/sql/analytics/001_business_kpis.sql)

### `src/`

Contains the main Python application logic.

Subfolders:
- `ingestion/`: sample data generation and raw landing logic
- `transformation/`: standardization, curated building, incremental state
- `warehouse/`: Redshift load plan generation
- `validation/`: data quality rules and validation framework
- `utils/`: config loading, logging, IO, date helpers

What you learn:
- how to structure a real Python data engineering codebase
- why responsibilities should be separated instead of mixing all logic in one script

### `tests/`

Contains basic unit tests.

What you learn:
- data engineering projects should be testable
- validation logic and helper logic should be verified like any software project

### `terraform/`

Reserved for future infrastructure-as-code work.

What you learn:
- production cloud platforms eventually need reproducible infrastructure provisioning
- IaC is often the next maturity step after local simulation

### `.env.example`

Shows what runtime environment variables would exist in a real cloud deployment.

What you learn:
- secrets and environment-specific settings should not be hard-coded in source code

### `docker-compose.yml`

Provides a starting point for running Airflow-related services locally.

What you learn:
- local platform simulation often relies on containers for orchestration or service emulation

### `requirements.txt`

Lists Python dependencies.

What you learn:
- reproducible environments are important for collaboration and portability

## Detailed Stack Explanation

This section explains the technologies used in the project and why they matter.

### Python

Python is the main language used for orchestration, ingestion, validation, file movement, and pipeline logic.

How it is used here:
- generate Myanmar business datasets
- organize ingestion workflows
- read config files
- run pipeline modules
- generate Redshift load plans
- implement validation logic

Why it matters:
- Python is the most common language in data engineering for glue code, automation, ETL, and orchestration

### Pandas

Pandas is used in the local simulation layer for fast data manipulation and validation.

How it is used here:
- read raw CSV files
- standardize data types and column names
- apply validation rules
- build curated dimensional outputs
- write processed and curated datasets

Why it matters:
- it is useful for lightweight ETL, testing, and local prototyping even if production scale later moves to Spark

### PySpark

PySpark represents the distributed processing mindset used by AWS Glue.

How it is used here:
- the project includes [glue_jobs/aws_glue_curated_job.py](C:/Users/HP/Desktop/AWS_ONE/glue_jobs/aws_glue_curated_job.py) as a Glue-style Spark implementation
- the project architecture is designed so local logic can map to Glue jobs

Why it matters:
- AWS Glue is built around Spark
- data engineers need to know when to use distributed processing for larger workloads

What an aspirant should notice:
- Pandas is used for local practicality
- PySpark is included to show cloud-scale ETL alignment
- this teaches the difference between local simulation and production-scale design

### Amazon S3

S3 is the conceptual storage backbone of the platform.

How it is used here:
- simulated locally through the `data/` folder
- raw, processed, and curated zones mimic S3 prefixes and partitioned paths

Why it matters:
- S3 is the foundation of many AWS data lakes
- partitioning strategy directly affects cost and performance

Key lesson:
- object storage is not just a folder dump
- good lake design requires conventions, partitioning, and layered responsibility

### AWS Glue

Glue is the ETL service this project is modeled around.

How it is used here:
- job boundaries reflect real Glue responsibilities
- raw-to-processed and processed-to-curated are separated
- Data Catalog behavior is simulated through metadata snapshots

Why it matters:
- Glue is a common AWS-native ETL tool
- it integrates with S3, Spark, the Data Catalog, and downstream analytics services

Key lesson:
- ETL is not one giant script
- Glue jobs should be purposeful, modular, and aligned to data zones

### Glue Data Catalog

The Data Catalog is the metadata layer that helps datasets become discoverable and queryable.

How it is used here:
- simulated with catalog snapshot output in `logs/`
- tracks datasets, zones, and partitions

Why it matters:
- in a real AWS platform, metadata is critical for schema discovery, Athena, governance, and operational visibility

Key lesson:
- data without metadata becomes difficult to manage at scale

### Amazon Redshift

Redshift is the warehouse target for curated analytics data.

How it is used here:
- star schema DDL is defined in SQL
- `COPY` commands are generated to load curated S3 data into Redshift

Why it matters:
- Redshift is a common AWS warehouse for BI and analytics workloads
- it is where business users often query well-modeled data

Key lesson:
- lake storage and warehouse serving are not the same thing
- curated outputs should be optimized before warehouse loading

### SQL

SQL is used for warehouse schema and business analytics.

How it is used here:
- create dimension and fact tables
- define reporting queries for revenue and payment insights

Why it matters:
- strong SQL is one of the most important data engineering skills

### Airflow

Airflow handles orchestration and task dependency management.

How it is used here:
- defines pipeline stages in a DAG
- shows the correct order of ingestion, transformation, metadata registration, and warehouse preparation

Why it matters:
- real platforms need reliable scheduling, retries, and observability

Key lesson:
- orchestration is the control layer of the data platform

### IAM

IAM represents the security model of the platform.

How it is used here:
- role separation is documented for ingestion, ETL, Redshift loading, and orchestration

Why it matters:
- cloud data engineering always includes access design
- least privilege is part of production readiness

### Parquet

Parquet is the columnar file format used in processed and curated zones.

How it is used here:
- processed data is written as Parquet
- curated facts and dimensions are written as Parquet

Why it matters:
- columnar formats reduce scan costs and improve analytics performance

Key lesson:
- choosing the right file format is an engineering decision, not just a storage detail

## Data Quality In Depth

This project includes a validation layer because production data is never perfect.

Checks covered:
- missing IDs
- invalid timestamps
- negative numeric values
- duplicate business keys
- structure for invalid reference checking

How it is used:
- validation happens before data reaches the curated business layer
- bad records can be routed to quarantine
- validation results are exported to logs

Why it matters:
- data quality is not optional
- clean dashboards depend on clean pipelines

What an aspirant learns:
- validation belongs inside the pipeline, not only in downstream dashboards

## Incremental Processing And Idempotency

The project demonstrates two important platform concepts:

### Incremental Processing

Instead of reprocessing everything all the time, jobs operate by date partitions.

Why it matters:
- reduces cost
- reduces runtime
- makes backfills and daily loads more manageable

### Idempotency

If the same partition is processed again, the system should avoid creating inconsistent duplicates.

How it is used here:
- source batches are stored with a batch id
- state files track the last successful partition
- partition-based writes make reruns safer

Why it matters:
- reliable pipelines must survive retries and reruns

## Cost Awareness In Depth

This project intentionally shows cost-aware design choices.

Examples:
- using Parquet instead of keeping everything as CSV
- partitioning by ingest date or business date
- separating cleaning from warehouse loading
- simulating streaming as micro-batches instead of forcing an always-on expensive stack
- minimizing full refresh behavior

What an aspirant learns:
- better architecture is not the same as using more services
- cost and performance tradeoffs are part of engineering maturity

## IAM Role Design

Basic role separation:
- `de-myanmar-ingestion-role`: writes raw data and logs
- `de-myanmar-glue-role`: reads raw data, writes processed and curated data, updates catalog metadata
- `de-myanmar-redshift-load-role`: reads curated data for Redshift `COPY`
- `de-myanmar-orchestrator-role`: triggers and monitors jobs

Security principles:
- least privilege
- separate operational responsibilities
- no broad admin dependency for normal pipeline work

Detailed notes are in [docs/iam_roles.md](C:/Users/HP/Desktop/AWS_ONE/docs/iam_roles.md).

## How To Run The Project Locally

### 1. Create and activate a virtual environment

```powershell
py -3 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Run ingestion

```powershell
python -m src.ingestion.run_ingestion
```

This generates Myanmar business data and lands it into the raw zone.

### 4. Run raw to processed

```powershell
python -m glue_jobs.raw_to_processed_job
```

This validates, standardizes, deduplicates, and writes Parquet outputs.

### 5. Run processed to curated

```powershell
python -m glue_jobs.processed_to_curated_job
```

This builds dimension and fact datasets.

### 6. Register catalog metadata

```powershell
python -m glue_jobs.catalog_register_job
```

This simulates Glue Data Catalog registration.

### 7. Build Redshift load plan

```powershell
python -m src.warehouse.build_load_plan
```

This generates the Redshift `COPY` SQL plan.

### 8. Or run the full local pipeline

```powershell
python -m src.pipeline_runner
```

### 9. Run tests

```powershell
pytest
```

## Key Entry Points

- [src/pipeline_runner.py](C:/Users/HP/Desktop/AWS_ONE/src/pipeline_runner.py): local orchestration entry point
- [src/ingestion/run_ingestion.py](C:/Users/HP/Desktop/AWS_ONE/src/ingestion/run_ingestion.py): batch landing entry point
- [glue_jobs/raw_to_processed_job.py](C:/Users/HP/Desktop/AWS_ONE/glue_jobs/raw_to_processed_job.py): raw-to-processed ETL
- [glue_jobs/processed_to_curated_job.py](C:/Users/HP/Desktop/AWS_ONE/glue_jobs/processed_to_curated_job.py): curated modeling ETL
- [glue_jobs/aws_glue_curated_job.py](C:/Users/HP/Desktop/AWS_ONE/glue_jobs/aws_glue_curated_job.py): AWS Glue-style PySpark reference
- [sql/redshift_schema/001_create_star_schema.sql](C:/Users/HP/Desktop/AWS_ONE/sql/redshift_schema/001_create_star_schema.sql): warehouse DDL
- [sql/analytics/001_business_kpis.sql](C:/Users/HP/Desktop/AWS_ONE/sql/analytics/001_business_kpis.sql): analytics SQL

## What A Data Engineering Aspirant Can Learn From This Project

This project teaches much more than how to write ETL scripts.

### Technical Learning

- how to design a layered data lake
- how to separate ingestion, transformation, metadata, and serving concerns
- how to use dimensional modeling for analytics
- how to think about incremental pipelines
- how validation fits into real platforms
- how orchestration fits around processing jobs
- how AWS services relate to one another in a data platform

### Engineering Maturity Learning

- how to make design tradeoffs
- how to think about cost, not just functionality
- how to document architecture decisions
- how to build for reruns, traceability, and operational clarity
- how to present a project in portfolio and interview settings

### Business Learning

- how technical models connect to business questions
- how retail entities such as customers, orders, payments, stores, and inventory interact
- how regional and payment-method insights can be derived from a warehouse model

## Example Interview Explanation

You can describe this project like this:

“I built a Myanmar cloud-native data platform that simulates an AWS production architecture. Raw retail data lands in an S3-style lake, then Glue-style ETL jobs validate, standardize, and transform it into processed Parquet datasets. A curated layer models the data into dimensions and facts for analytics, and Redshift load plans are generated from the curated zone. I also included metadata registration, watermark-based incremental processing, IAM role separation, and cost-aware choices like partitioning and Parquet.”

## Project Structure

```text
myanmar-cloud-data-platform-aws/
|-- airflow/
|-- configs/
|-- data/
|-- docs/
|-- glue_jobs/
|-- logs/
|-- sql/
|   |-- redshift_schema/
|   `-- analytics/
|-- src/
|   |-- ingestion/
|   |-- transformation/
|   |-- warehouse/
|   |-- validation/
|   `-- utils/
|-- tests/
|-- terraform/
|-- .env.example
|-- docker-compose.yml
|-- requirements.txt
`-- README.md
```

## Future Improvements

- deploy the same design to actual AWS services
- add Terraform for S3, Glue, IAM, and Redshift provisioning
- add Athena query examples
- add dbt for curated-to-warehouse semantic modeling
- add Great Expectations or Deequ for richer data quality
- add CI/CD for tests and deployment checks

## Final Summary

This project is about showing that you can think like a real data engineer, not just write scripts. It combines data modeling, platform design, validation, orchestration, metadata, warehouse thinking, and cost-aware AWS architecture into one coherent capstone. For a data engineering aspirant, it is valuable because it teaches both implementation and system design, which is exactly what strong portfolio projects should do.

## Real AWS MVP

The repository now also includes the first scaffold for a real AWS deployment path.

Start here:
- [docs/aws_mvp_deployment_plan.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_mvp_deployment_plan.md)
- [docs/aws_runbook.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_runbook.md)
- [docs/aws_glue_job_guide.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_glue_job_guide.md)
- [docs/aws_curated_job_guide.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_curated_job_guide.md)
- [docs/aws_upload_commands.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_upload_commands.md)
- [docs/aws_curated_upload_commands.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_curated_upload_commands.md)
- [terraform/README.md](C:/Users/HP/Desktop/AWS_ONE/terraform/README.md)
- [terraform/terraform.tfvars.example](C:/Users/HP/Desktop/AWS_ONE/terraform/terraform.tfvars.example)

What the Terraform layer currently supports:
- S3 data lake bucket
- standard lake prefixes
- Glue Data Catalog database
- Glue IAM service role
- optional Redshift Serverless and load role

Recommended order:
1. Deploy S3 + Glue + IAM first
2. Upload raw sample data and Glue scripts
3. Upload the AWS-native Glue script
4. Run one real Glue job
4. Validate S3 outputs
5. Enable Redshift later when you want the full warehouse demo

## Real AWS MVP Completed

The project now has a successfully executed AWS MVP on a real AWS account.

Completed in AWS:
- S3 bucket for the data lake
- raw data uploaded to S3
- Glue script job for raw-to-processed
- processed Parquet datasets written to S3
- Glue crawler for processed data
- Glue Catalog registration for processed tables
- Glue script job for processed-to-curated
- curated dimensions and facts written to S3
- Glue crawler for curated data
- Glue Catalog registration for curated tables

Verified curated catalog tables:
- `dim_customer`
- `dim_date`
- `dim_product`
- `dim_region`
- `dim_store`
- `fact_inventory`
- `fact_order_items`
- `fact_orders`
- `fact_payments`

Supporting AWS deployment and results docs:
- [docs/aws_mvp_deployment_plan.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_mvp_deployment_plan.md)
- [docs/aws_runbook.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_runbook.md)
- [docs/aws_mvp_results.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_mvp_results.md)
- [docs/project_journey.md](C:/Users/HP/Desktop/AWS_ONE/docs/project_journey.md)
- [docs/showcase_storyline.md](C:/Users/HP/Desktop/AWS_ONE/docs/showcase_storyline.md)
- [docs/learning_guide.md](C:/Users/HP/Desktop/AWS_ONE/docs/learning_guide.md)
- [docs/aws_glue_job_guide.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_glue_job_guide.md)
- [docs/aws_curated_job_guide.md](C:/Users/HP/Desktop/AWS_ONE/docs/aws_curated_job_guide.md)

## Athena Demo Queries

Athena is the recommended first query layer for the AWS MVP because it is faster and cheaper to validate than Redshift.

Athena-ready demo SQL is in:
- [sql/analytics/002_athena_demo_queries.sql](C:/Users/HP/Desktop/AWS_ONE/sql/analytics/002_athena_demo_queries.sql)

Recommended Athena query sequence:
- validate fact table access with `count(*)`
- analyze payment method mix
- analyze store distribution by city
- analyze inventory health
- analyze daily revenue trend

## Recommended Portfolio Evidence

For GitHub and interview presentation, capture:
- S3 bucket screenshot showing `raw`, `processed`, and `curated`
- Glue job success screens
- Glue crawler success screens
- Glue Catalog table list with processed and curated datasets
- Athena query result screenshots

## Screenshot Guide

Use these screenshots to make the project feel real and easy to understand.

### 1. S3 Lake Structure

What to capture:
- bucket root showing `raw`, `processed`, `curated`, `scripts`, and `athena-results`

Caption idea:
- "Amazon S3 data lake structure for the Myanmar cloud-native data platform"

### 2. Glue Jobs

What to capture:
- job list showing the raw-to-processed and processed-to-curated jobs

Caption idea:
- "AWS Glue jobs used to build processed and curated layers in the cloud"

### 3. Glue Crawlers

What to capture:
- crawler list showing processed and curated crawlers with `Succeeded` status

Caption idea:
- "Glue crawlers used to register processed and curated datasets in the Data Catalog"

### 4. Glue Catalog Tables

What to capture:
- `myanmar_retail_catalog` with both processed and curated tables visible

Caption idea:
- "Glue Data Catalog tables for both processed operational datasets and curated analytical models"

### 5. Athena Query Result

Best query for screenshot:

```sql
select
    payment_method,
    count(*) as total_payments
from fact_payments
group by payment_method
order by total_payments desc;
```

Caption idea:
- "Athena query showing payment-method analytics from curated fact tables"

## How To Present This Project

Best presentation flow:

1. Myanmar retail business context
2. architecture overview
3. local platform build
4. real AWS MVP deployment
5. engineering problems and how they were solved
6. curated facts and dimensions
7. Athena-ready analytics layer
8. future Redshift phase

Use these supporting docs:
- [docs/showcase_storyline.md](C:/Users/HP/Desktop/AWS_ONE/docs/showcase_storyline.md)
- [docs/project_journey.md](C:/Users/HP/Desktop/AWS_ONE/docs/project_journey.md)
- [docs/presentation_pitches.md](C:/Users/HP/Desktop/AWS_ONE/docs/presentation_pitches.md)

## Presentation Pitches

Ready-to-use project presentation pitches are available in:
- [docs/presentation_pitches.md](C:/Users/HP/Desktop/AWS_ONE/docs/presentation_pitches.md)

Included:
- 30-second pitch
- 60-second pitch
- 2-minute deep dive

## Best Interview Summary

You can now describe the project like this:

"I first built the platform locally to validate the architecture and transformations, then deployed a real AWS MVP. In AWS, I used S3 for the lake, Glue script jobs for raw-to-processed and processed-to-curated transformations, Glue crawlers for schema discovery, Glue Data Catalog for metadata, and Athena as the first cloud query layer over curated fact and dimension tables. This let me demonstrate both platform design and real cloud execution in a cost-conscious way."
