"""Tests enforcing SQLite-only database policy and schema integrity."""

from sqlalchemy import inspect

from app.core.database import create_sqlite_engine, engine
import pytest


def test_sqlite_only_policy_rejects_other_dbs():
    for url in ("postgresql://u:p@h/db", "mysql://u:p@h/db", "mongodb://h/db"):
        with pytest.raises(ValueError, match="SQLite is the ONLY"):
            create_sqlite_engine(url)


def test_all_12_normalized_tables_exist():
    tables = set(inspect(engine).get_table_names())
    expected = {
        "users",
        "city_zones",
        "locations",
        "traffic_records",
        "rainfall_records",
        "pollution_records",
        "energy_records",
        "emergency_incidents",
        "predictions",
        "simulation_scenarios",
        "simulation_results",
        "audit_logs",
    }
    assert expected.issubset(tables)
