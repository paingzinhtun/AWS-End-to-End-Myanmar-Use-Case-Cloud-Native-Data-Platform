from __future__ import annotations

from datetime import date
from pathlib import Path

from glue_jobs.catalog_register_job import run as run_catalog_register
from glue_jobs.processed_to_curated_job import run as run_processed_to_curated
from glue_jobs.raw_to_processed_job import run as run_raw_to_processed
from src.ingestion.run_ingestion import run as run_ingestion
from src.utils.logging_utils import configure_logger
from src.warehouse.build_load_plan import run as run_redshift_plan


def run_pipeline(root: str | Path) -> None:
    run_date = date.today().isoformat()
    root_path = Path(root)
    logger = configure_logger("pipeline_runner", root_path / "logs" / "pipeline_runner.log")

    logger.info("Starting ingestion step")
    run_ingestion(root_path)
    logger.info("Starting raw to processed step")
    run_raw_to_processed(root_path, run_date)
    logger.info("Starting processed to curated step")
    run_processed_to_curated(root_path, run_date)
    logger.info("Registering Glue catalog metadata")
    run_catalog_register(root_path, run_date)
    logger.info("Building Redshift load plan")
    run_redshift_plan(root_path, run_date)
    logger.info("Pipeline completed")


if __name__ == "__main__":
    run_pipeline(Path(__file__).resolve().parents[1])
