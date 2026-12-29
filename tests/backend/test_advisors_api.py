"""Tests for Explainable AI and urban advisor REST endpoints."""


def test_models_explain_returns_all_four_models(client):
    res = client.get("/api/v1/models/explain")
    assert res.status_code == 200
    data = res.json()
    for key in ("traffic", "flood", "pollution", "energy"):
        assert isinstance(data[key], list)
        assert len(data[key]) > 0


def test_energy_and_flood_advisors_provenance(client):
    energy = client.get("/api/v1/advisors/energy")
    assert energy.status_code == 200
    assert energy.json()["data_source"] == "PREDICTED"

    flood = client.get("/api/v1/advisors/flood")
    assert flood.status_code == 200
    assert flood.json()["data_source"] == "PREDICTED"
    assert flood.json()["count"] == 12
