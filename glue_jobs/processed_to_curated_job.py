from __future__ import annotations

from pathlib import Path

from src.transformation.curated_builder import build_curated_layer
from src.transformation.state import read_watermark, write_watermark
from src.utils.config import build_project_paths, load_config
from src.utils.logging_utils import configure_logger


def run(root: str | Path, load_date: str) -> None:
    config = load_config(Path(root) / "configs" / "base_config.yaml")
    paths = build_project_paths(root, config)
    logger = configure_logger(
        "glue_processed_to_curated", paths.logs / "glue_processed_to_curated.log"
    )
    last_successful_partition = read_watermark(paths.state, "processed_to_curated")
    if last_successful_partition == load_date:
        logger.info(
            "Skipping processed_to_curated because watermark already matches %s",
            load_date,
        )
        return
    outputs = build_curated_layer(paths.processed, paths.curated, load_date)
    for dataset_name, output_path in outputs.items():
        logger.info("Built curated dataset %s at %s", dataset_name, output_path)
    write_watermark(paths.state, "processed_to_curated", load_date)


if __name__ == "__main__":
    from datetime import date

    run(Path(__file__).resolve().parents[1], date.today().isoformat())
