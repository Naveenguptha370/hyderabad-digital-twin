"""Unit tests for smart energy optimization advisor."""

from app.services.energy_advisor import recommend_energy_actions


def test_recommend_energy_actions_prioritizes_high_load():
    sample = {
        "zones": [
            {"code": "HITEC", "name": "HITEC City", "energy": {"demand_mw": 250.0, "load_factor": 0.94, "renewable_ratio": 0.14}},
            {"code": "JUBI", "name": "Jubilee Hills", "energy": {"demand_mw": 120.0, "load_factor": 0.55, "renewable_ratio": 0.16}},
        ]
    }
    recs = recommend_energy_actions(sample)
    assert recs[0]["zone_code"] == "HITEC"
    assert recs[0]["priority"] == "high"
    assert recs[0]["action"] == "peak_shaving"
    assert recs[1]["action"] == "rooftop_solar_expansion"
