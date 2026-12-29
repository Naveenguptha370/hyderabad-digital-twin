"""Unit tests for flood mitigation planner."""

from app.services.flood_advisor import plan_flood_mitigation


def test_plan_flood_mitigation_ranks_low_elevation_higher():
    sample = {
        "zones": [
            {"code": "CHAR", "name": "Charminar", "elevation_m": 506.0, "drainage_capacity": 0.41, "flood": {"waterlogging_depth_cm": 28.0, "drainage_load_ratio": 1.1}},
            {"code": "JUBI", "name": "Jubilee Hills", "elevation_m": 582.0, "drainage_capacity": 0.76, "flood": {"waterlogging_depth_cm": 0.5, "drainage_load_ratio": 0.2}},
        ]
    }
    plans = plan_flood_mitigation(sample)
    assert plans[0]["zone_code"] == "CHAR"
    assert plans[0]["recommended_pumps"] == 4
    assert plans[1]["recommended_pumps"] == 0
