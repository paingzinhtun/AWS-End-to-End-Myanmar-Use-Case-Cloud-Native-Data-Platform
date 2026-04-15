from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class ProjectPaths:
    root: Path
    data: Path
    raw: Path
    processed: Path
    curated: Path
    quarantine: Path
    warehouse: Path
    state: Path
    logs: Path


def load_config(config_path: str | Path) -> dict[str, Any]:
    with Path(config_path).open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def build_project_paths(root: str | Path, config: dict[str, Any]) -> ProjectPaths:
    root_path = Path(root)
    storage = config["storage"]
    data_root = root_path / "data"
    return ProjectPaths(
        root=root_path,
        data=data_root,
        raw=data_root / storage["raw_prefix"],
        processed=data_root / storage["processed_prefix"],
        curated=data_root / storage["curated_prefix"],
        quarantine=data_root / storage["quarantine_prefix"],
        warehouse=data_root / storage["warehouse_prefix"],
        state=data_root / config["processing"]["state_prefix"],
        logs=root_path / "logs",
    )
