from __future__ import annotations

from pathlib import Path


def build_copy_command(
    schema: str,
    table_name: str,
    s3_path: str,
    iam_role_arn: str,
) -> str:
    return f"""
copy {schema}.{table_name}
from '{s3_path}'
iam_role '{iam_role_arn}'
format as parquet
statupdate on
compupdate auto;
""".strip()


def export_copy_manifest(output_path: str | Path, commands: dict[str, str]) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n\n".join(commands.values()), encoding="utf-8")
    return path
