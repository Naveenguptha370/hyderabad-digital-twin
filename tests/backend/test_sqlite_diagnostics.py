"""Unit tests for SQLite diagnostics and backup integrity verification."""

from app.core.database import backup_sqlite_database, engine
from app.services.sqlite_diagnostics import (
    get_sqlite_diagnostics,
    verify_sqlite_backup_integrity,
)


def test_sqlite_diagnostics_reports_wal_and_integrity(test_db_path):
    report = get_sqlite_diagnostics(engine, test_db_path)
    assert report["engine"] == "sqlite"
    assert report["integrity_check"].lower() == "ok"
    assert report["foreign_keys_enabled"] is True
    assert report["journal_mode"] == "wal"
    assert report["busy_timeout_ms"] == 5000
    assert report["table_count"] >= 12
    assert report["row_counts"]["city_zones"] == 12


def test_backup_integrity_check_passes(test_db_path, tmp_backup_dir):
    backup = backup_sqlite_database(test_db_path, tmp_backup_dir)
    assert verify_sqlite_backup_integrity(backup) is True
