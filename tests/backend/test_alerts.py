"""Unit tests for smart-city threshold alert evaluation."""

from app.services.alerts import evaluate_city_alerts


def test_evaluate_city_alerts_prioritizes_critical():
    snapshot = {
        "zones": [
            {
                "code": "CHAR",
                "name": "Charminar",
                "traffic": {"congestion_index": 88.0},
                "flood": {"waterlogging_depth_cm": 32.0},
                "pollution": {"aqi": 260.0},
                "energy": {"load_factor": 0.97},
            },
            {
                "code": "JUBI",
                "name": "Jubilee Hills",
                "traffic": {"congestion_index": 35.0},
                "flood": {"waterlogging_depth_cm": 0.0},
                "pollution": {"aqi": 68.0},
                "energy": {"load_factor": 0.55},
            },
        ]
    }
    alerts = evaluate_city_alerts(snapshot)
    assert len(alerts) == 4
    assert all(a["severity"] == "critical" for a in alerts)
    assert all(a["data_source"] == "SIMULATED" for a in alerts)
