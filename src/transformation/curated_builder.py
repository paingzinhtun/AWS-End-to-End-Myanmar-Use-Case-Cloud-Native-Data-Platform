from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.utils.dates import date_key_from_iso
from src.utils.io import read_dataset, write_dataset


def _latest_partition_path(dataset_root: Path) -> Path:
    partitions = sorted([path for path in dataset_root.iterdir() if path.is_dir()])
    return partitions[-1]


def _load_latest(processed_root: str | Path, dataset_name: str) -> pd.DataFrame:
    dataset_root = Path(processed_root) / dataset_name
    partition_root = _latest_partition_path(dataset_root)
    dataset_file = next(partition_root.glob("*"))
    return read_dataset(dataset_file)


def build_curated_layer(
    processed_root: str | Path, curated_root: str | Path, load_date: str
) -> dict[str, Path]:
    customers = _load_latest(processed_root, "customers")
    products = _load_latest(processed_root, "products")
    regions = _load_latest(processed_root, "regions")
    stores = _load_latest(processed_root, "stores")
    orders = _load_latest(processed_root, "orders")
    order_items = _load_latest(processed_root, "order_items")
    payments = _load_latest(processed_root, "payments")
    inventory = _load_latest(processed_root, "inventory")

    dim_customer = customers.assign(is_active=True)
    dim_product = products.assign(is_active=True)
    dim_region = regions.assign(is_active=True)
    dim_store = stores.assign(is_active=True)

    order_dates = pd.to_datetime(orders["order_date"], errors="coerce").dt.date
    payment_dates = pd.to_datetime(
        payments["payment_timestamp"], errors="coerce", utc=True
    ).dt.date
    inventory_dates = pd.to_datetime(
        inventory["snapshot_date"], errors="coerce"
    ).dt.date
    all_dates = pd.Series(
        pd.concat([order_dates, payment_dates, inventory_dates], ignore_index=True)
    ).dropna()
    all_dates = pd.to_datetime(all_dates.astype(str), errors="coerce").dropna().drop_duplicates().sort_values()
    dim_date = pd.DataFrame({"full_date": all_dates.dt.date.astype(str)})
    dim_date["date_key"] = dim_date["full_date"].apply(date_key_from_iso)
    dim_date["day_of_week"] = pd.to_datetime(dim_date["full_date"]).dt.dayofweek + 1
    dim_date["day_name"] = pd.to_datetime(dim_date["full_date"]).dt.day_name()
    dim_date["month_number"] = pd.to_datetime(dim_date["full_date"]).dt.month
    dim_date["month_name"] = pd.to_datetime(dim_date["full_date"]).dt.month_name()
    dim_date["quarter_number"] = pd.to_datetime(dim_date["full_date"]).dt.quarter
    dim_date["year_number"] = pd.to_datetime(dim_date["full_date"]).dt.year

    fact_orders = orders.copy()
    fact_orders["order_date_key"] = fact_orders["order_date"].apply(date_key_from_iso)
    fact_orders["net_amount_mmk"] = fact_orders["order_total_mmk"]

    fact_order_items = order_items.merge(
        orders[["order_id", "customer_id", "store_id", "order_date"]],
        on="order_id",
        how="left",
    )
    fact_order_items["order_date_key"] = fact_order_items["order_date"].apply(
        date_key_from_iso
    )

    payments["payment_date"] = (
        pd.to_datetime(payments["payment_timestamp"], utc=True).dt.date.astype(str)
    )
    fact_payments = payments.copy()
    fact_payments["payment_date_key"] = fact_payments["payment_date"].apply(
        date_key_from_iso
    )

    fact_inventory = inventory.copy()
    fact_inventory["snapshot_date_key"] = fact_inventory["snapshot_date"].apply(
        date_key_from_iso
    )

    outputs = {
        "dim_customer": write_dataset(
            dim_customer,
            Path(curated_root) / "dim_customer" / f"load_date={load_date}",
            "dim_customer.parquet",
        ),
        "dim_product": write_dataset(
            dim_product,
            Path(curated_root) / "dim_product" / f"load_date={load_date}",
            "dim_product.parquet",
        ),
        "dim_region": write_dataset(
            dim_region,
            Path(curated_root) / "dim_region" / f"load_date={load_date}",
            "dim_region.parquet",
        ),
        "dim_store": write_dataset(
            dim_store,
            Path(curated_root) / "dim_store" / f"load_date={load_date}",
            "dim_store.parquet",
        ),
        "dim_date": write_dataset(
            dim_date,
            Path(curated_root) / "dim_date" / f"load_date={load_date}",
            "dim_date.parquet",
        ),
        "fact_orders": write_dataset(
            fact_orders,
            Path(curated_root) / "fact_orders" / f"order_date={load_date}",
            "fact_orders.parquet",
        ),
        "fact_order_items": write_dataset(
            fact_order_items,
            Path(curated_root) / "fact_order_items" / f"order_date={load_date}",
            "fact_order_items.parquet",
        ),
        "fact_payments": write_dataset(
            fact_payments,
            Path(curated_root) / "fact_payments" / f"payment_date={load_date}",
            "fact_payments.parquet",
        ),
        "fact_inventory": write_dataset(
            fact_inventory,
            Path(curated_root) / "fact_inventory" / f"snapshot_date={load_date}",
            "fact_inventory.parquet",
        ),
    }
    return outputs
