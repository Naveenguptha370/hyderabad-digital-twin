"""SQLite-only health, integrity check, and table row-count diagnostics."""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any

from sqlalchemy import Engine, inspect, text


def get_sqlite_diagnostics(engine: Engine, db_path: str | Path) -> dict[str, Any]:
    """Inspect SQLite journal mode, integrity_check, file size, and row counts."""
    path = Path(db_path)
    file_size_bytes = path.stat().st_size if path.exists() else 0

    with engine.connect() as conn:
        integrity = conn.execute(text("PRAGMA integrity_check;")).scalar()
        foreign_keys = conn.execute(text("PRAGMA foreign_keys;")).scalar()
        journal_mode = conn.execute(text("PRAGMA journal_mode;")).scalar()
        busy_timeout = conn.execute(text("PRAGMA busy_timeout;")).scalar()

        table_names = sorted(inspect(conn).get_table_names())
        row_counts: dict[str, int] = {}
        for name in table_names:
            count = conn.execute(text(f'SELECT COUNT(*) FROM "{name}"')).scalar()
            row_counts[name] = int(count or 0)

    return {
        "engine": "sqlite",
        "path": str(path),
        "file_size_bytes": file_size_bytes,
        "integrity_check": str(integrity),
        "foreign_keys_enabled": bool(foreign_keys == 1),
        "journal_mode": str(journal_mode).lower(),
        "busy_timeout_ms": int(busy_timeout or 0),
        "table_count": len(table_names),
        "row_counts": row_counts,
    }


def verify_sqlite_backup_integrity(backup_path: str | Path) -> bool:
    """Verify that a SQLite backup file passes PRAGMA integrity_check."""
    path = Path(backup_path)
    if not path.exists():
        raise FileNotFoundError(f"Backup file not found: {path}")
    with sqlite3.connect(path) as conn:
        result = conn.execute("PRAGMA integrity_check;").fetchone()
    return bool(result and str(result[0]).lower() == "ok")
