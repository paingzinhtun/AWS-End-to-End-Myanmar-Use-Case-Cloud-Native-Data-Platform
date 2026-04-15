from __future__ import annotations

"""
Glue-style PySpark job kept intentionally close to what would run in AWS Glue.
It is not required for the local portfolio demo path, but it shows how the same
curated transformation would be expressed in a native Spark/Glue runtime.
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lit, to_date


def run(
    processed_base_path: str,
    curated_base_path: str,
    load_date: str,
) -> None:
    spark = (
        SparkSession.builder.appName("myanmar-glue-curated-job")
        .config("spark.sql.sources.partitionOverwriteMode", "dynamic")
        .getOrCreate()
    )

    orders = spark.read.parquet(f"{processed_base_path}/orders/*/*.parquet")
    customers = spark.read.parquet(f"{processed_base_path}/customers/*/*.parquet")
    stores = spark.read.parquet(f"{processed_base_path}/stores/*/*.parquet")
    products = spark.read.parquet(f"{processed_base_path}/products/*/*.parquet")
    order_items = spark.read.parquet(f"{processed_base_path}/order_items/*/*.parquet")
    payments = spark.read.parquet(f"{processed_base_path}/payments/*/*.parquet")
    inventory = spark.read.parquet(f"{processed_base_path}/inventory/*/*.parquet")
    regions = spark.read.parquet(f"{processed_base_path}/regions/*/*.parquet")

    dim_customer = customers.withColumn("load_date", lit(load_date))
    dim_product = products.withColumn("load_date", lit(load_date))
    dim_store = stores.withColumn("load_date", lit(load_date))
    dim_region = regions.withColumn("load_date", lit(load_date))

    fact_orders = (
        orders.withColumn("order_date", to_date(col("order_timestamp")))
        .withColumn("net_amount_mmk", col("order_total_mmk"))
    )
    fact_order_items = order_items.join(
        orders.select("order_id", "customer_id", "store_id", "order_timestamp"),
        on="order_id",
        how="left",
    ).withColumn("order_date", to_date(col("order_timestamp")))
    fact_payments = payments.withColumn("payment_date", to_date(col("payment_timestamp")))
    fact_inventory = inventory.withColumn("snapshot_date", to_date(col("snapshot_date")))

    dim_customer.write.mode("overwrite").partitionBy("load_date").parquet(
        f"{curated_base_path}/dim_customer"
    )
    dim_product.write.mode("overwrite").partitionBy("load_date").parquet(
        f"{curated_base_path}/dim_product"
    )
    dim_store.write.mode("overwrite").partitionBy("load_date").parquet(
        f"{curated_base_path}/dim_store"
    )
    dim_region.write.mode("overwrite").partitionBy("load_date").parquet(
        f"{curated_base_path}/dim_region"
    )
    fact_orders.write.mode("overwrite").partitionBy("order_date").parquet(
        f"{curated_base_path}/fact_orders"
    )
    fact_order_items.write.mode("overwrite").partitionBy("order_date").parquet(
        f"{curated_base_path}/fact_order_items"
    )
    fact_payments.write.mode("overwrite").partitionBy("payment_date").parquet(
        f"{curated_base_path}/fact_payments"
    )
    fact_inventory.write.mode("overwrite").partitionBy("snapshot_date").parquet(
        f"{curated_base_path}/fact_inventory"
    )

    spark.stop()
