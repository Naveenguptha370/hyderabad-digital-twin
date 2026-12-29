"""Tests for online SQLite backup helper."""

import sqlite3

from app.core.database import backup_sqlite_database


def test_sqlite_online_backup_creates_valid_copy(test_db_path, tmp_backup_dir):
    backup_file = backup_sqlite_database(test_db_path, tmp_backup_dir)
    assert backup_file.exists()
    with sqlite3.connect(backup_file) as conn:
        count = conn.execute("SELECT COUNT(*) FROM city_zones;").fetchone()[0]
    assert count == 12
