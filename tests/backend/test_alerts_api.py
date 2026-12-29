"""Tests for smart-city alerts router."""

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.v1.alerts import router as alerts_router


def test_alerts_router_returns_filtered_items():
    mini = FastAPI()
    mini.include_router(alerts_router, prefix="/api/v1")
    with TestClient(mini) as c:
        res = c.get("/api/v1/alerts")
        assert res.status_code == 200
        body = res.json()
        assert body["data_source"] == "SIMULATED"
        assert isinstance(body["items"], list)
