"""
SQLite-backed URL store.
The database file (urls.db) is created automatically on first run.
"""

import sqlite3
import os
from datetime import datetime, timezone
from typing import Optional

DB_PATH = os.getenv("DB_PATH", "urls.db")


def _connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Create the urls table if it doesn't exist. Call once at startup."""
    with _connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS urls (
                code        TEXT PRIMARY KEY,
                original_url TEXT NOT NULL,
                created_at  TEXT NOT NULL,
                clicks      INTEGER NOT NULL DEFAULT 0
            )
        """)
        conn.commit()


def save(code: str, original_url: str) -> None:
    created_at = datetime.now(timezone.utc).isoformat()
    with _connect() as conn:
        conn.execute(
            "INSERT INTO urls (code, original_url, created_at, clicks) VALUES (?, ?, ?, 0)",
            (code, original_url, created_at),
        )
        conn.commit()


def find(code: str) -> Optional[dict]:
    with _connect() as conn:
        row = conn.execute("SELECT * FROM urls WHERE code = ?", (code,)).fetchone()
    return dict(row) if row else None


def increment_clicks(code: str) -> None:
    with _connect() as conn:
        conn.execute("UPDATE urls SET clicks = clicks + 1 WHERE code = ?", (code,))
        conn.commit()


def all_entries() -> list[dict]:
    with _connect() as conn:
        rows = conn.execute("SELECT * FROM urls ORDER BY created_at DESC").fetchall()
    return [dict(row) for row in rows]
