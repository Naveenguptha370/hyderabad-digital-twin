"""Tests for scenario simulation engine and persistence in SQLite."""


def test_simulation_run_and_history(client):
    res = client.post(
        "/api/v1/simulations/run",
        json={
            "name": "Monsoon Stress Test",
            "rainfall_multiplier": 1.8,
            "vehicle_multiplier": 1.3,
            "population_multiplier": 1.1,
            "energy_multiplier": 1.15,
            "emission_multiplier": 1.2,
            "save": True,
        },
    )
    assert res.status_code == 200
    data = res.json()
    assert data["data_source"] == "PREDICTED"
    assert len(data["zone_impacts"]) == 12
    assert 0.0 <= data["overall_risk_score"] <= 100.0

    hist = client.get("/api/v1/simulations/history")
    assert hist.status_code == 200
    assert any(item["name"] == "Monsoon Stress Test" for item in hist.json()["items"])
