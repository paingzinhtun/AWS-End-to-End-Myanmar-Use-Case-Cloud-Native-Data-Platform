from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.utils.io import write_dataset


def land_raw_dataset(
    dataset_name: str,
    df: pd.DataFrame,
    raw_root: str | Path,
    ingest_date: str,
    source_batch_id: str,
) -> Path:
    target = (
        Path(raw_root)
        / dataset_name
        / f"ingest_date={ingest_date}"
        / f"source_batch_id={source_batch_id}"
    )
    return write_dataset(df, target, f"{dataset_name}.csv")
