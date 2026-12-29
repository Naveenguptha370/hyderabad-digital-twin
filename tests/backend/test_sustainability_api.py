"""Tests for /api/v1/sustainability endpoints."""

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.v1.sustainability import router as sustain_router


def test_sustainability_router_endpoints():
    mini = FastAPI()
    mini.include_router(sustain_router, prefix="/api/v1")
    with TestClient(mini) as c:
        for path in ("water", "waste", "noise", "walkability", "carbon", "resilience"):
            res = c.get(f"/api/v1/sustainability/{path}")
            assert res.status_code == 200
            assert len(res.json()["items"]) == 12
