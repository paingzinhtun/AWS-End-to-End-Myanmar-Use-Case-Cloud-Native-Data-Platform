from __future__ import annotations

from datetime import datetime, timezone


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def date_key_from_iso(date_value: str) -> int:
    return int(date_value.replace("-", ""))
