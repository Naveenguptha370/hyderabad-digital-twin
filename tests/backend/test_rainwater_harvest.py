"""Unit tests for rainwater harvesting estimator."""

from app.services.rainwater_harvest import estimate_rainwater_harvest_liters


def test_rainwater_harvest_calculation():
    res = estimate_rainwater_harvest_liters(100.0, 20.0, 0.85)
    assert res["captured_liters"] == 1700.0
