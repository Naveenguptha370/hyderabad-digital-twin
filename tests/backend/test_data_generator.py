"""Tests for synthetic data generator provenance and determinism."""

from app.ml.data_generator import HYDERABAD_ZONES, compute_aqi, generate_zone_timeseries


def test_generator_is_deterministic_and_labeled():
    s1 = generate_zone_timeseries(HYDERABAD_ZONES[0], hours=12, seed=99)
    s2 = generate_zone_timeseries(HYDERABAD_ZONES[0], hours=12, seed=99)
    assert s1["traffic"][0]["vehicle_count"] == s2["traffic"][0]["vehicle_count"]
    assert s1["traffic"][0]["is_simulated"] is True
    assert s1["traffic"][0]["data_source"] == "SIMULATED"


def test_compute_aqi_bounded():
    assert 15.0 <= compute_aqi(35.0, 60.0, 28.0) <= 500.0
    assert compute_aqi(200.0, 320.0, 90.0) > compute_aqi(20.0, 35.0, 15.0)
