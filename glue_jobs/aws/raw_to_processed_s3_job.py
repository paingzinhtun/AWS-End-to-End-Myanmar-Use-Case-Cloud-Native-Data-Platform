from __future__ import annotations

import sys

from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from pyspark.sql import DataFrame
from pyspark.sql import functions as F


REQUIRED_ARGS = [
    "JOB_NAME",
    "bucket_name",
    "partition_date",
    "catalog_database",
]


def standardize_dataset(dataset_name: str, df: DataFrame) -> DataFrame:
    for column in df.columns:
        df = df.withColumnRenamed(column, column.strip().lower())

    if dataset_name == "orders":
        return (
            df.withColumn("order_timestamp", F.to_timestamp("order_timestamp"))
            .withColumn("order_date", F.to_date("order_timestamp"))
            .dropDuplicates(["order_id"])
            .filter(F.col("order_id").isNotNull())
            .filter(F.col("order_timestamp").isNotNull())
            .filter(F.col("order_total_mmk") >= 0)
        )

    if dataset_name in {"customers", "products", "regions", "stores"}:
        id_column = {
            "customers": "customer_id",
            "products": "product_id",
            "regions": "region_id",
            "stores": "store_id",
        }[dataset_name]
        return df.dropDuplicates([id_column]).filter(F.col(id_column).isNotNull())

    if dataset_name == "payments":
        return df.filter(F.col("payment_amount_mmk") >= 0)

    if dataset_name == "order_items":
        return df.filter(F.col("quantity") >= 0).filter(F.col("line_amount_mmk") >= 0)

    if dataset_name == "inventory":
        return (
            df.filter(F.col("quantity_on_hand") >= 0)
            .filter(F.col("reorder_level") >= 0)
            .dropDuplicates(["inventory_id"])
        )

    return df.dropDuplicates()


def write_processed_dataset(
    dataset_name: str,
    df: DataFrame,
    bucket_name: str,
    partition_date: str,
) -> None:
    target_path = f"s3://{bucket_name}/processed/{dataset_name}/"
    (
        df.withColumn("partition_date", F.lit(partition_date))
        .write.mode("overwrite")
        .partitionBy("partition_date")
        .parquet(target_path)
    )


def register_catalog_table(
    glue_context: GlueContext,
    bucket_name: str,
    catalog_database: str,
    dataset_name: str,
) -> None:
    sink = glue_context.getSink(
        connection_type="s3",
        path=f"s3://{bucket_name}/processed/{dataset_name}/",
        enableUpdateCatalog=True,
        partitionKeys=["partition_date"],
    )
    sink.setCatalogInfo(
        catalogDatabase=catalog_database,
        catalogTableName=dataset_name,
    )
    sink.setFormat("glueparquet")


def main() -> None:
    args = getResolvedOptions(sys.argv, REQUIRED_ARGS)

    sc = SparkContext()
    glue_context = GlueContext(sc)
    spark = glue_context.spark_session
    job = Job(glue_context)
    job.init(args["JOB_NAME"], args)

    bucket_name = args["bucket_name"]
    partition_date = args["partition_date"]
    catalog_database = args["catalog_database"]

    datasets = [
        "customers",
        "products",
        "regions",
        "stores",
        "orders",
        "order_items",
        "payments",
        "inventory",
        "order_events",
    ]

    for dataset_name in datasets:
        source_path = f"s3://{bucket_name}/raw/{dataset_name}/ingest_date={partition_date}/"
        raw_df = spark.read.option("header", True).csv(source_path)
        processed_df = standardize_dataset(dataset_name, raw_df)
        write_processed_dataset(dataset_name, processed_df, bucket_name, partition_date)
        register_catalog_table(glue_context, bucket_name, catalog_database, dataset_name)

    job.commit()


if __name__ == "__main__":
    main()
