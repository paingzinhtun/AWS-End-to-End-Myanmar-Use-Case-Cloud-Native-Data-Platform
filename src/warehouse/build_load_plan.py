from __future__ import annotations

from pathlib import Path

from src.utils.config import build_project_paths, load_config
from src.warehouse.redshift_loader import build_copy_command, export_copy_manifest


def run(root: str | Path, load_date: str) -> Path:
    config = load_config(Path(root) / "configs" / "base_config.yaml")
    paths = build_project_paths(root, config)
    schema = config["warehouse"]["schema"]
    iam_role_arn = config["warehouse"]["iam_role_arn"]

    table_s3_paths = {
        "dim_customer": f"s3://{config['storage']['bucket_name']}/curated/dim_customer/load_date={load_date}/",
        "dim_product": f"s3://{config['storage']['bucket_name']}/curated/dim_product/load_date={load_date}/",
        "dim_store": f"s3://{config['storage']['bucket_name']}/curated/dim_store/load_date={load_date}/",
        "dim_date": f"s3://{config['storage']['bucket_name']}/curated/dim_date/load_date={load_date}/",
        "dim_region": f"s3://{config['storage']['bucket_name']}/curated/dim_region/load_date={load_date}/",
        "fact_orders": f"s3://{config['storage']['bucket_name']}/curated/fact_orders/order_date={load_date}/",
        "fact_order_items": f"s3://{config['storage']['bucket_name']}/curated/fact_order_items/order_date={load_date}/",
        "fact_payments": f"s3://{config['storage']['bucket_name']}/curated/fact_payments/payment_date={load_date}/",
        "fact_inventory": f"s3://{config['storage']['bucket_name']}/curated/fact_inventory/snapshot_date={load_date}/",
    }

    commands = {
        table_name: build_copy_command(schema, table_name, s3_path, iam_role_arn)
        for table_name, s3_path in table_s3_paths.items()
    }
    return export_copy_manifest(paths.warehouse / f"redshift_copy_plan_{load_date}.sql", commands)


if __name__ == "__main__":
    from datetime import date

    run(Path(__file__).resolve().parents[2], date.today().isoformat())
