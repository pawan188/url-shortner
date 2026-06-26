"""
In-memory URL store.
Maps short code → { original_url, created_at, clicks }

To persist data, swap this dict out for a database (SQLite, PostgreSQL, Redis, etc.)
"""

from datetime import datetime, timezone
from typing import Optional

_store: dict[str, dict] = {}


def save(code: str, original_url: str) -> None:
    _store[code] = {
        "original_url": original_url,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "clicks": 0,
    }


def find(code: str) -> Optional[dict]:
    return _store.get(code)


def increment_clicks(code: str) -> None:
    if code in _store:
        _store[code]["clicks"] += 1


def all_entries() -> list[dict]:
    return [{"code": code, **data} for code, data in _store.items()]
