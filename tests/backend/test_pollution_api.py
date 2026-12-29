"""Tests for air pollution and AQI telemetry API."""


def test_pollution_overview(client):
    res = client.get("/api/v1/pollution")
    assert res.status_code == 200
    data = res.json()
    assert data["data_source"] == "SIMULATED"
    assert len(data["hotspots"]) == 12
    assert "pm25" in data["hotspots"][0]
    assert "aqi" in data["hotspots"][0]
