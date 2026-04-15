from src.warehouse.redshift_loader import build_copy_command


def test_build_copy_command_contains_target():
    command = build_copy_command(
        schema="retail_analytics",
        table_name="fact_orders",
        s3_path="s3://bucket/curated/fact_orders/order_date=2026-04-14/",
        iam_role_arn="arn:aws:iam::123456789012:role/demo",
    )

    assert "copy retail_analytics.fact_orders" in command.lower()
    assert "format as parquet" in command.lower()
