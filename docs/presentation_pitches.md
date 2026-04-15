# Presentation Pitches

This document provides short and extended ways to present the Myanmar Cloud-Native Data Platform in interviews, portfolio reviews, and networking conversations.

## 30-Second Pitch

"I built a Myanmar cloud-native data platform that starts with raw retail data, processes it through layered ETL, and models it into analytics-ready fact and dimension tables. I first validated the design locally, then deployed a real AWS MVP using S3, Glue jobs, Glue crawlers, and Glue Data Catalog, with Athena-ready curated outputs for analytics."

## 60-Second Pitch

"This project is an end-to-end Myanmar retail data platform built to show real data engineering readiness. I designed it in two stages. First, I built the full pipeline locally so I could validate ingestion, data quality checks, processed Parquet outputs, and curated dimensional models. Then I deployed a real AWS MVP using Terraform, S3, Glue jobs, Glue crawlers, and Glue Data Catalog. In AWS, I successfully ran ETL jobs that produced both processed and curated layers in S3, registered them in the catalog, and prepared the curated layer for Athena analytics. The project demonstrates architecture design, cloud execution, modeling maturity, and troubleshooting in a realistic business context."

## 2-Minute Deep Dive

"The project models a Myanmar retail and e-commerce business operating across cities like Yangon, Mandalay, Naypyidaw, and Taunggyi. The business context includes customers, products, stores, orders, payments, and inventory, with Myanmar-specific payment methods such as KBZPay, Wave Pay, AYA Pay, and Cash on Delivery.

I built the platform using a layered lakehouse-style design with raw, processed, and curated zones. The local version helped me validate the architecture safely: I generated business data, ingested it into a raw zone, validated and standardized it into processed Parquet datasets, and then modeled it into dimensions and facts such as dim_customer, dim_product, dim_store, dim_date, fact_orders, and fact_payments.

After the local design worked, I deployed a real AWS MVP. I used Terraform to provision the S3 data lake, Glue Data Catalog database, and IAM roles. Then I uploaded the raw data and created AWS-native Glue scripts for raw-to-processed and processed-to-curated transformations. I used Glue crawlers to register processed and curated schemas in the catalog. Along the way, I had to troubleshoot real engineering issues like AWS credential setup, Terraform path problems, Glue concurrency limits, incorrect Glue Studio script paths, and schema registration gaps.

The final result is a real AWS data platform with S3 lake layers, Glue ETL, cataloged tables, and Athena-ready curated analytics outputs. It shows both implementation skill and system design thinking, which is exactly what I wanted this capstone to demonstrate."

## Best Interview Closing

"If I extended this further, the next step would be loading the curated layer into Redshift for a full warehouse-serving pattern. But I intentionally stopped at a strong AWS MVP first so the project stays cost-aware while still proving real cloud execution."
