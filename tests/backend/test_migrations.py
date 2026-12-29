"""Tests for SQLite versioned schema migrations."""

from app.core.database import engine
from app.core.migrations import get_current_version, run_migrations


def test_migrations_are_idempotent():
    v_before = get_current_version(engine)
    assert v_before >= 1
    applied = run_migrations(engine)
    assert applied == []
    assert get_current_version(engine) == v_before
