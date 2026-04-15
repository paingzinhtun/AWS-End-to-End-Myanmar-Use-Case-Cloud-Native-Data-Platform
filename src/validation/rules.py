from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

import pandas as pd


@dataclass(frozen=True)
class ValidationIssue:
    dataset: str
    rule_name: str
    invalid_count: int
    details: str


def missing_id_check(df: pd.DataFrame, dataset: str, id_column: str) -> ValidationIssue | None:
    invalid_count = int(df[id_column].isna().sum())
    if invalid_count == 0:
        return None
    return ValidationIssue(dataset, "missing_id_check", invalid_count, f"Null {id_column} values found")


def duplicate_check(df: pd.DataFrame, dataset: str, key_columns: Iterable[str]) -> ValidationIssue | None:
    invalid_count = int(df.duplicated(list(key_columns)).sum())
    if invalid_count == 0:
        return None
    return ValidationIssue(dataset, "duplicate_check", invalid_count, f"Duplicate keys for {list(key_columns)}")


def negative_value_check(df: pd.DataFrame, dataset: str, column: str) -> ValidationIssue | None:
    invalid_count = int((df[column] < 0).sum())
    if invalid_count == 0:
        return None
    return ValidationIssue(dataset, "negative_value_check", invalid_count, f"Negative values in {column}")


def timestamp_parse_check(df: pd.DataFrame, dataset: str, column: str) -> ValidationIssue | None:
    parsed = pd.to_datetime(df[column], errors="coerce", utc=True)
    invalid_count = int(parsed.isna().sum())
    if invalid_count == 0:
        return None
    return ValidationIssue(dataset, "timestamp_parse_check", invalid_count, f"Invalid timestamps in {column}")
