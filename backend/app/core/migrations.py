"""Lightweight versioned SQLite schema migrations (no external DB needed)."""

from __future__ import annotations

from sqlalchemy import Engine, text

from app.core.database import Base

SCHEMA_VERSION = 1

MIGRATION_NOTES: dict[int, str] = {
    1: "Initial normalized 12-table Hyderabad Digital Twin SQLite schema with indexes.",
}


def ensure_migrations_table(engine: Engine) -> None:
    with engine.begin() as conn:
        conn.execute(
            text(
                """
                CREATE TABLE IF NOT EXISTS schema_migrations (
                    version INTEGER PRIMARY KEY,
                    description TEXT NOT NULL,
                    applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                );
                """
            )
        )


def get_current_version(engine: Engine) -> int:
    ensure_migrations_table(engine)
    with engine.connect() as conn:
        row = conn.execute(text("SELECT COALESCE(MAX(version), 0) FROM schema_migrations;")).scalar()
        return int(row or 0)


def run_migrations(engine: Engine) -> list[int]:
    """Create/upgrade SQLite schema idempotently and record applied versions."""
    ensure_migrations_table(engine)
    current = get_current_version(engine)
    applied: list[int] = []

    if current < 1:
        # Import models so metadata is fully populated before create_all
        import app.models  # noqa: F401

        Base.metadata.create_all(bind=engine)
        with engine.begin() as conn:
            conn.execute(
                text(
                    "INSERT INTO schema_migrations (version, description) VALUES (:v, :d)"
                ),
                {"v": 1, "d": MIGRATION_NOTES[1]},
            )
        applied.append(1)

    return applied
