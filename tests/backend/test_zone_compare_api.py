"""Tests for zone comparison REST endpoint."""

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.v1.zone_compare import router as compare_router


def test_compare_zones_endpoint():
    mini = FastAPI()
    mini.include_router(compare_router, prefix="/api/v1")
    with TestClient(mini) as c:
        res = c.get("/api/v1/zones-compare?codes=HITEC,CHAR")
        assert res.status_code == 200
        assert res.json()["compared_count"] == 2

        bad = c.get("/api/v1/zones-compare?codes=NOPE")
        assert bad.status_code == 400
