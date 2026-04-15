from __future__ import annotations

import json
from pathlib import Path

from src.utils.config import build_project_paths, load_config


def run(root: str | Path, registration_date: str) -> Path:
    config = load_config(Path(root) / "configs" / "base_config.yaml")
    paths = build_project_paths(root, config)
    catalog_entries = []

    for zone_name in ["processed", "curated"]:
        zone_root = getattr(paths, zone_name)
        for dataset_root in sorted([path for path in zone_root.iterdir() if path.is_dir()]):
            partitions = sorted([path.name for path in dataset_root.iterdir() if path.is_dir()])
            catalog_entries.append(
                {
                    "database": "myanmar_retail_catalog",
                    "table_name": dataset_root.name,
                    "zone": zone_name,
                    "partitions": partitions,
                    "registered_at": registration_date,
                }
            )

    output_path = paths.logs / f"glue_catalog_snapshot_{registration_date}.json"
    output_path.write_text(json.dumps(catalog_entries, indent=2), encoding="utf-8")
    return output_path


if __name__ == "__main__":
    from datetime import date

    run(Path(__file__).resolve().parents[1], date.today().isoformat())
