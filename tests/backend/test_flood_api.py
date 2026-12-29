"""Tests for flood and drainage telemetry API."""


def test_flood_overview(client):
    res = client.get("/api/v1/flood")
    assert res.status_code == 200
    data = res.json()
    assert data["data_source"] == "SIMULATED"
    assert len(data["risk_zones"]) == 12
    assert "waterlogging_depth_cm" in data["risk_zones"][0]
