from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Iterable

import pandas as pd

from src.validation.rules import (
    ValidationIssue,
    duplicate_check,
    missing_id_check,
    negative_value_check,
    timestamp_parse_check,
)


class DatasetValidator:
    def __init__(self) -> None:
        self.issues: list[ValidationIssue] = []

    def validate_orders(self, df: pd.DataFrame) -> list[ValidationIssue]:
        checks = [
            missing_id_check(df, "orders", "order_id"),
            duplicate_check(df, "orders", ["order_id"]),
            timestamp_parse_check(df, "orders", "order_timestamp"),
            negative_value_check(df, "orders", "order_total_mmk"),
        ]
        return self._collect(checks)

    def validate_generic_ids(self, df: pd.DataFrame, dataset: str, id_column: str) -> list[ValidationIssue]:
        checks = [
            missing_id_check(df, dataset, id_column),
            duplicate_check(df, dataset, [id_column]),
        ]
        return self._collect(checks)

    def validate_non_negative(self, df: pd.DataFrame, dataset: str, columns: Iterable[str]) -> list[ValidationIssue]:
        checks = [negative_value_check(df, dataset, column) for column in columns]
        return self._collect(checks)

    def export_report(self, output_path: str | Path) -> None:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame([asdict(issue) for issue in self.issues]).to_csv(output_path, index=False)

    def _collect(self, checks: Iterable[ValidationIssue | None]) -> list[ValidationIssue]:
        valid_issues = [issue for issue in checks if issue is not None]
        self.issues.extend(valid_issues)
        return valid_issues
