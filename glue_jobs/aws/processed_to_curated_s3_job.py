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
]


def read_processed_dataset(spark, bucket_name: str, dataset_name: str, partition_date: str) -> DataFrame:
    path = (
        f"s3://{bucket_name}/processed/"
        f"{dataset_name}/partition_date={partition_date}/"
    )
    return spark.read.parquet(path)


def write_curated_dataset(
    df: DataFrame,
    bucket_name: str,
    dataset_name: str,
    partition_column: str,
) -> None:
    target_path = f"s3://{bucket_name}/curated/{dataset_name}/"
    (
        df.write.mode("overwrite")
        .partitionBy(partition_column)
        .parquet(target_path)
    )


def build_dim_date(orders: DataFrame, payments: DataFrame, inventory: DataFrame, partition_date: str) -> DataFrame:
    order_dates = orders.select(F.to_date("order_date").alias("full_date"))
    payment_dates = payments.select(F.to_date("payment_timestamp").alias("full_date"))
    inventory_dates = inventory.select(F.to_date("snapshot_date").alias("full_date"))

    all_dates = (
        order_dates.unionByName(payment_dates)
        .unionByName(inventory_dates)
        .filter(F.col("full_date").isNotNull())
        .dropDuplicates(["full_date"])
    )

    return (
        all_dates.withColumn("date_key", F.date_format("full_date", "yyyyMMdd").cast("int"))
        .withColumn("day_of_week", F.dayofweek("full_date"))
        .withColumn("day_name", F.date_format("full_date", "EEEE"))
        .withColumn("month_number", F.month("full_date"))
        .withColumn("month_name", F.date_format("full_date", "MMMM"))
        .withColumn("quarter_number", F.quarter("full_date"))
        .withColumn("year_number", F.year("full_date"))
        .withColumn("load_date", F.lit(partition_date))
    )


def main() -> None:
    args = getResolvedOptions(sys.argv, REQUIRED_ARGS)

    sc = SparkContext()
    glue_context = GlueContext(sc)
    spark = glue_context.spark_session
    job = Job(glue_context)
    job.init(args["JOB_NAME"], args)

    bucket_name = args["bucket_name"]
    partition_date = args["partition_date"]

    customers = read_processed_dataset(spark, bucket_name, "customers", partition_date)
    products = read_processed_dataset(spark, bucket_name, "products", partition_date)
    regions = read_processed_dataset(spark, bucket_name, "regions", partition_date)
    stores = read_processed_dataset(spark, bucket_name, "stores", partition_date)
    orders = read_processed_dataset(spark, bucket_name, "orders", partition_date)
    order_items = read_processed_dataset(spark, bucket_name, "order_items", partition_date)
    payments = read_processed_dataset(spark, bucket_name, "payments", partition_date)
    inventory = read_processed_dataset(spark, bucket_name, "inventory", partition_date)

    dim_customer = customers.withColumn("load_date", F.lit(partition_date))
    dim_product = products.withColumn("load_date", F.lit(partition_date))
    dim_region = regions.withColumn("load_date", F.lit(partition_date))
    dim_store = stores.withColumn("load_date", F.lit(partition_date))
    dim_date = build_dim_date(orders, payments, inventory, partition_date)

    fact_orders = (
        orders.withColumn("order_date", F.to_date("order_date"))
        .withColumn("order_date_key", F.date_format("order_date", "yyyyMMdd").cast("int"))
        .withColumn("net_amount_mmk", F.col("order_total_mmk").cast("double"))
    )

    fact_order_items = (
        order_items.join(
            orders.select("order_id", "customer_id", "store_id", "order_date"),
            on="order_id",
            how="left",
        )
        .withColumn("order_date", F.to_date("order_date"))
        .withColumn("order_date_key", F.date_format("order_date", "yyyyMMdd").cast("int"))
    )

    fact_payments = (
        payments.withColumn("payment_date", F.to_date("payment_timestamp"))
        .withColumn("payment_date_key", F.date_format("payment_date", "yyyyMMdd").cast("int"))
    )

    fact_inventory = (
        inventory.withColumn("snapshot_date", F.to_date("snapshot_date"))
        .withColumn(
            "snapshot_date_key",
            F.date_format("snapshot_date", "yyyyMMdd").cast("int"),
        )
    )

    write_curated_dataset(dim_customer, bucket_name, "dim_customer", "load_date")
    write_curated_dataset(dim_product, bucket_name, "dim_product", "load_date")
    write_curated_dataset(dim_region, bucket_name, "dim_region", "load_date")
    write_curated_dataset(dim_store, bucket_name, "dim_store", "load_date")
    write_curated_dataset(dim_date, bucket_name, "dim_date", "load_date")

    write_curated_dataset(fact_orders, bucket_name, "fact_orders", "order_date")
    write_curated_dataset(fact_order_items, bucket_name, "fact_order_items", "order_date")
    write_curated_dataset(fact_payments, bucket_name, "fact_payments", "payment_date")
    write_curated_dataset(fact_inventory, bucket_name, "fact_inventory", "snapshot_date")

    job.commit()


if __name__ == "__main__":
    main()
