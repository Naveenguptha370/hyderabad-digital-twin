"""Tests for energy consumption and solar generation telemetry API."""


def test_energy_overview(client):
    res = client.get("/api/v1/energy")
    assert res.status_code == 200
    data = res.json()
    assert data["data_source"] == "SIMULATED"
    assert data["total_demand_mw"] > 0
    assert len(data["zones"]) == 12
