"""Unit tests for smart LED lighting savings estimator."""

from app.services.street_lighting import estimate_lighting_savings


def test_lighting_savings_positive():
    res = estimate_lighting_savings(1000, 40.0)
    assert res["saved_kwh_night"] > 0
    assert res["saved_kwh_night"] < res["baseline_kwh_night"]
