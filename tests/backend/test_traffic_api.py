"""Tests for traffic telemetry overview and hotspot ranking API."""


def test_traffic_overview_and_filter(client):
    res = client.get("/api/v1/traffic")
    assert res.status_code == 200
    data = res.json()
    assert data["data_source"] == "SIMULATED"
    assert len(data["hotspots"]) == 12
    assert data["alternative_route_example"]["reachable"] is True

    filtered = client.get("/api/v1/traffic?zone_code=HITEC&limit=10")
    assert filtered.status_code == 200
    assert len(filtered.json()["history"]) == 10
