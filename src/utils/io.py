from __future__ import annotations

from pathlib import Path

import pandas as pd


def write_dataset(df: pd.DataFrame, output_path: str | Path, file_name: str) -> Path:
    path = Path(output_path)
    path.mkdir(parents=True, exist_ok=True)
    full_path = path / file_name
    if full_path.suffix == ".parquet":
        df.to_parquet(full_path, index=False)
    else:
        df.to_csv(full_path, index=False)
    return full_path


def read_dataset(input_path: str | Path) -> pd.DataFrame:
    path = Path(input_path)
    if path.suffix == ".parquet":
        return pd.read_parquet(path)
    return pd.read_csv(path)
