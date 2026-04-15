from __future__ import annotations

from pathlib import Path

from src.transformation.standardize import validate_and_write_processed
from src.transformation.state import read_watermark, write_watermark
from src.utils.config import build_project_paths, load_config
from src.utils.io import read_dataset
from src.utils.logging_utils import configure_logger
from src.validation.validator import DatasetValidator


def run(root: str | Path, partition_date: str) -> None:
    config = load_config(Path(root) / "configs" / "base_config.yaml")
    paths = build_project_paths(root, config)
    logger = configure_logger(
        "glue_raw_to_processed", paths.logs / "glue_raw_to_processed.log"
    )
    validator = DatasetValidator()
    last_successful_partition = read_watermark(paths.state, "raw_to_processed")
    if last_successful_partition == partition_date:
        logger.info("Skipping raw_to_processed because watermark already matches %s", partition_date)
        return

    raw_datasets = [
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
    for dataset_name in raw_datasets:
        dataset_root = paths.raw / dataset_name
        latest_batch = sorted(dataset_root.glob("ingest_date=*/source_batch_id=*"))[-1]
        dataset_file = next(latest_batch.glob("*.csv"))
        df = read_dataset(dataset_file)
        written_path, issues = validate_and_write_processed(
            dataset_name=dataset_name,
            df=df,
            processed_root=paths.processed,
            quarantine_root=paths.quarantine,
            partition_date=partition_date,
            validator=validator,
        )
        logger.info(
            "Processed %s to %s with %s issues", dataset_name, written_path, len(issues)
        )

    validator.export_report(paths.logs / f"validation_report_{partition_date}.csv")
    write_watermark(paths.state, "raw_to_processed", partition_date)


if __name__ == "__main__":
    from datetime import date

    run(Path(__file__).resolve().parents[1], date.today().isoformat())
