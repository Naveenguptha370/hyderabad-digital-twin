"""Tests for AI City Assistant grounding and REAL/SIMULATED/PREDICTED labeling."""


def test_assistant_rainfall_scenario_tags_predicted(client):
    res = client.post(
        "/api/v1/assistant/query",
        json={"question": "What happens if rainfall increases by 40%?"},
    )
    assert res.status_code == 200
    data = res.json()
    assert "PREDICTED" in data["data_sources"]
    assert "SIMULATED" in data["data_sources"]
    assert len(data["highlights"]) == 3


def test_assistant_traffic_and_pollution_queries(client):
    for q in (
        "What are the most congested areas?",
        "Which areas have the highest pollution?",
        "How can emergency response improve?",
    ):
        res = client.post("/api/v1/assistant/query", json={"question": q})
        assert res.status_code == 200
        assert "SIMULATED" in res.json()["data_sources"]
