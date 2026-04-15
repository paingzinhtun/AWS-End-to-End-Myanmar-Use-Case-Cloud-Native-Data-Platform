from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.utils.io import write_dataset
from src.validation.validator import DatasetValidator


def standardize_orders(df: pd.DataFrame) -> pd.DataFrame:
    standardized = df.copy()
    standardized["order_timestamp"] = pd.to_datetime(
        standardized["order_timestamp"], errors="coerce", utc=True
    )
    standardized["order_date"] = standardized["order_timestamp"].dt.date.astype(str)
    standardized["payment_method"] = standardized["payment_method"].str.strip()
    return standardized.drop_duplicates(subset=["order_id"])


def standardize_generic(df: pd.DataFrame) -> pd.DataFrame:
    standardized = df.copy()
    standardized.columns = [column.strip().lower() for column in standardized.columns]
    return standardized.drop_duplicates()


def validate_and_write_processed(
    dataset_name: str,
    df: pd.DataFrame,
    processed_root: str | Path,
    quarantine_root: str | Path,
    partition_date: str,
    validator: DatasetValidator,
) -> tuple[Path, list]:
    standardized = standardize_orders(df) if dataset_name == "orders" else standardize_generic(df)

    if dataset_name == "orders":
        issues = validator.validate_orders(standardized)
        valid_df = standardized[
            standardized["order_id"].notna() & standardized["order_timestamp"].notna()
        ]
    elif dataset_name in {"customers", "products", "stores", "regions"}:
        id_column = {
            "customers": "customer_id",
            "products": "product_id",
            "stores": "store_id",
            "regions": "region_id",
        }[dataset_name]
        issues = validator.validate_generic_ids(standardized, dataset_name, id_column)
        valid_df = standardized[standardized[id_column].notna()]
    elif dataset_name == "payments":
        issues = validator.validate_non_negative(
            standardized, dataset_name, ["payment_amount_mmk"]
        )
        valid_df = standardized[standardized["payment_amount_mmk"] >= 0]
    elif dataset_name == "order_items":
        issues = validator.validate_non_negative(
            standardized, dataset_name, ["quantity", "line_amount_mmk"]
        )
        valid_df = standardized[
            (standardized["quantity"] >= 0) & (standardized["line_amount_mmk"] >= 0)
        ]
    else:
        numeric_columns = [
            column
            for column in standardized.columns
            if column in {"quantity_on_hand", "reorder_level"}
        ]
        issues = validator.validate_non_negative(standardized, dataset_name, numeric_columns)
        valid_df = standardized

    invalid_df = standardized.loc[~standardized.index.isin(valid_df.index)]
    if not invalid_df.empty:
        write_dataset(
            invalid_df,
            Path(quarantine_root) / dataset_name / f"partition_date={partition_date}",
            f"{dataset_name}_invalid.csv",
        )

    target_path = Path(processed_root) / dataset_name / f"partition_date={partition_date}"
    written_path = write_dataset(valid_df, target_path, f"{dataset_name}.parquet")
    return written_path, issues
