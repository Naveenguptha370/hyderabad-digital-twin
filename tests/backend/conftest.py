"""Shared pytest fixtures using an isolated temporary SQLite database."""

from __future__ import annotations

import os
import tempfile
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

_TMP_DIR = Path(tempfile.mkdtemp(prefix="hyd_dt_test_"))
_TEST_DB = _TMP_DIR / "test_hyderabad.db"
_TEST_ARTIFACTS = _TMP_DIR / "artifacts"

os.environ["SQLITE_DB_PATH"] = str(_TEST_DB)
os.environ["SQLITE_BACKUP_DIR"] = str(_TMP_DIR / "backups")
os.environ["ML_ARTIFACTS_DIR"] = str(_TEST_ARTIFACTS)
os.environ["RATE_LIMIT_REQUESTS_PER_MINUTE"] = "10000"

from app.core.database import Base, SessionLocal, engine
from app.core.migrations import run_migrations
from app.core.security import create_access_token, rate_limiter
from app.main import app
from app.ml.model_registry import get_model_registry
from app.services.seeder import seed_database


@pytest.fixture(scope="session", autouse=True)
def setup_test_environment():
    Base.metadata.drop_all(bind=engine)
    run_migrations(engine)
    db = SessionLocal()
    try:
        seed_database(db, hours=36)
    finally:
        db.close()
    get_model_registry().train_all(hours=36)
    yield


@pytest.fixture()
def db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture()
def client():
    rate_limiter.reset()
    with TestClient(app) as c:
        yield c


@pytest.fixture()
def admin_headers():
    token = create_access_token("admin@hyderabaddt.local", "admin")
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture()
def viewer_headers():
    token = create_access_token("viewer@hyderabaddt.local", "viewer")
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture()
def test_db_path() -> Path:
    return _TEST_DB


@pytest.fixture()
def tmp_backup_dir() -> Path:
    return _TMP_DIR / "backups"
