"""Tests for /api/v1/microclimate endpoints."""

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.v1.microclimate import router as micro_router


def test_microclimate_endpoints():
    mini = FastAPI()
    mini.include_router(micro_router, prefix="/api/v1")
    with TestClient(mini) as c:
        assert c.get("/api/v1/microclimate/dispersion").status_code == 200
        assert c.get("/api/v1/microclimate/lighting?lamps=500").status_code == 200
        assert c.get("/api/v1/microclimate/parking?occupied=90&total=100").status_code == 200
        assert c.get("/api/v1/microclimate/school-safety").status_code == 200
