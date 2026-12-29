"""Tests for health and root metadata endpoints."""


def test_root_and_health(client):
    root = client.get("/")
    assert root.status_code == 200
    assert root.json()["database"] == "SQLite ONLY"

    health = client.get("/api/v1/health")
    assert health.status_code == 200
    data = health.json()
    assert data["status"] == "ok"
    assert data["database"] == "sqlite"
    assert data["schema_version"] >= 1
    assert data["ml_ready"] is True
