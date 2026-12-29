"""Tests for RBAC-protected SQLite diagnostics endpoint."""

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.v1.db_diagnostics import router as diag_router


def test_db_diagnostics_requires_auth_and_works_for_admin(admin_headers, viewer_headers):
    mini = FastAPI()
    mini.include_router(diag_router, prefix="/api/v1")
    with TestClient(mini) as c:
        assert c.get("/api/v1/admin/db-diagnostics").status_code == 401
        assert c.get("/api/v1/admin/db-diagnostics", headers=viewer_headers).status_code == 403
        ok = c.get("/api/v1/admin/db-diagnostics", headers=admin_headers)
        assert ok.status_code == 200
        assert ok.json()["engine"] == "sqlite"
        assert ok.json()["integrity_check"].lower() == "ok"
