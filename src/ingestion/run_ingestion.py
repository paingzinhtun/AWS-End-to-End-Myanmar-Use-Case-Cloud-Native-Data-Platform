from __future__ import annotations

from pathlib import Path

from src.ingestion.data_generator import generate_all_datasets
from src.ingestion.s3_landing import land_raw_dataset
from src.utils.config import build_project_paths, load_config
from src.utils.dates import utc_now
from src.utils.logging_utils import configure_logger


def run(root: str | Path) -> None:
    config = load_config(Path(root) / "configs" / "base_config.yaml")
    paths = build_project_paths(root, config)
    logger = configure_logger("ingestion", paths.logs / "ingestion.log")
    ingest_date = utc_now().date().isoformat()
    source_batch_id = utc_now().strftime("%Y%m%d%H%M%S")

    datasets = generate_all_datasets()
    for dataset_name, df in datasets.items():
        written_path = land_raw_dataset(dataset_name, df, paths.raw, ingest_date, source_batch_id)
        logger.info("Landed %s rows for %s to %s", len(df), dataset_name, written_path)


if __name__ == "__main__":
    run(Path(__file__).resolve().parents[2])
