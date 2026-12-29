"""SQLite database engine, session factory, WAL configuration, and online backup."""

from __future__ import annotations

import sqlite3
from collections.abc import Generator
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from sqlalchemy import Engine, create_engine, event
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import get_settings


class Base(DeclarativeBase):
    """Declarative base for all normalized SQLite ORM models."""


def _configure_sqlite_pragmas(dbapi_connection: Any, _connection_record: Any) -> None:
    """Enforce foreign keys, WAL journaling, and busy timeout on every SQLite connection."""
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON;")
    cursor.execute("PRAGMA journal_mode=WAL;")
    cursor.execute("PRAGMA synchronous=NORMAL;")
    cursor.execute("PRAGMA busy_timeout=5000;")
    cursor.close()


def create_sqlite_engine(database_url: str) -> Engine:
    if not database_url.startswith("sqlite:"):
        raise ValueError("Policy violation: SQLite is the ONLY permitted database.")
    engine = create_engine(
        database_url,
        connect_args={"check_same_thread": False},
        future=True,
        pool_pre_ping=True,
    )
    event.listen(engine, "connect", _configure_sqlite_pragmas)
    return engine


settings = get_settings()
engine = create_sqlite_engine(settings.sqlite_url)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)


def get_db() -> Generator[Session, None, None]:
    """FastAPI dependency yielding a scoped SQLAlchemy SQLite session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def backup_sqlite_database(source_path: str | Path, backup_dir: str | Path) -> Path:
    """Create a hot, transactionally consistent SQLite backup via the backup API."""
    src = Path(source_path)
    if not src.exists():
        raise FileNotFoundError(f"SQLite database not found: {src}")
    dest_dir = Path(backup_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    dest = dest_dir / f"{src.stem}_{stamp}.db"

    with sqlite3.connect(src) as src_conn, sqlite3.connect(dest) as dst_conn:
        src_conn.backup(dst_conn)
    return dest
