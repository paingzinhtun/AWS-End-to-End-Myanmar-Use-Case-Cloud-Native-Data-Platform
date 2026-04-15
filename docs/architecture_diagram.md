# Architecture Diagram

```text
           +-------------------------------+
           | Myanmar Retail Source Systems |
           | customers, orders, payments   |
           +---------------+---------------+
                           |
                           v
              +------------+-------------+
              | Ingestion Layer          |
              | Python batch + events    |
              +------------+-------------+
                           |
                           v
              +------------+-------------+
              | S3 Raw Zone              |
              | raw/<dataset>/date=...   |
              +------------+-------------+
                           |
                           v
              +------------+-------------+
              | AWS Glue ETL             |
              | clean, validate, enrich  |
              +------------+-------------+
                           |
            +--------------+---------------+
            |                              |
            v                              v
   +--------+---------+          +---------+--------+
   | S3 Processed     |          | Glue Data Catalog |
   | conformed data   |          | metadata/partitions|
   +--------+---------+          +---------+--------+
            |                              |
            +--------------+---------------+
                           |
                           v
              +------------+-------------+
              | S3 Curated Zone          |
              | dimensions + facts       |
              +------------+-------------+
                           |
                           v
              +------------+-------------+
              | Amazon Redshift          |
              | analytics warehouse      |
              +------------+-------------+
                           |
                           v
              +------------+-------------+
              | SQL Analytics / BI       |
              +--------------------------+
```
