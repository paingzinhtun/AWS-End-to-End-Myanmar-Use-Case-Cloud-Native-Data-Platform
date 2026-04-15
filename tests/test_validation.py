import pandas as pd

from src.validation.validator import DatasetValidator


def test_validate_orders_finds_invalid_rows():
    df = pd.DataFrame(
        [
            {"order_id": "ORD1", "order_timestamp": "2026-01-02T10:00:00", "order_total_mmk": 1000},
            {"order_id": None, "order_timestamp": "bad-ts", "order_total_mmk": -20},
        ]
    )
    validator = DatasetValidator()
    issues = validator.validate_orders(df)

    assert len(issues) == 3
    assert {issue.rule_name for issue in issues} == {
        "missing_id_check",
        "timestamp_parse_check",
        "negative_value_check",
    }
