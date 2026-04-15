from __future__ import annotations

from pathlib import Path


def read_watermark(state_root: str | Path, pipeline_name: str) -> str | None:
    path = Path(state_root) / f"{pipeline_name}.txt"
    if not path.exists():
        return None
    return path.read_text(encoding="utf-8").strip() or None


def write_watermark(state_root: str | Path, pipeline_name: str, value: str) -> Path:
    path = Path(state_root) / f"{pipeline_name}.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value, encoding="utf-8")
    return path
