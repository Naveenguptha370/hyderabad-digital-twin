"""Tests for CSV export REST endpoint."""

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.v1.exports import router as exports_router


def test_export_csv_endpoint_returns_csv_and_rejects_bad_domain():
    mini = FastAPI()
    mini.include_router(exports_router, prefix="/api/v1")
    with TestClient(mini) as c:
        ok = c.get("/api/v1/exports/traffic.csv")
        assert ok.status_code == 200
        assert "zone_code" in ok.text
        assert "text/csv" in ok.headers["content-type"]

        bad = c.get("/api/v1/exports/unknown.csv")
        assert bad.status_code == 400
