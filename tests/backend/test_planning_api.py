"""Tests for /api/v1/planning endpoints."""

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.v1.planning import router as planning_router


def test_planning_router_endpoints():
    mini = FastAPI()
    mini.include_router(planning_router, prefix="/api/v1")
    with TestClient(mini) as c:
        for path in (
            "/api/v1/planning/uhi",
            "/api/v1/planning/green-corridors?target_pct=25",
            "/api/v1/planning/ev-charging?ev_share=0.2",
            "/api/v1/planning/transit-shift?shift_pct=15",
            "/api/v1/planning/drainage-roi?upgrade_pct=30",
        ):
            res = c.get(path)
            assert res.status_code == 200
            assert res.json()["data_source"] == "PREDICTED"
