"""Tests for urban insights REST router."""

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.v1.insights import router as insights_router


def test_insights_endpoints():
    mini = FastAPI()
    mini.include_router(insights_router, prefix="/api/v1")
    with TestClient(mini) as c:
        aqi = c.get("/api/v1/insights/aqi-advisory?aqi=215")
        assert aqi.status_code == 200
        assert aqi.json()["category"] == "Poor"

        presets = c.get("/api/v1/insights/presets")
        assert presets.status_code == 200
        assert len(presets.json()["items"]) >= 4

        cov = c.get("/api/v1/insights/emergency-coverage?sla_minutes=20")
        assert cov.status_code == 200
        assert cov.json()["data_source"] == "SIMULATED"
