"""Unit tests for solid-waste estimator."""

from app.services.waste_estimator import estimate_daily_waste


def test_estimate_daily_waste():
    res = estimate_daily_waste(250_000, 1.2)
    assert res["waste_tons_per_day"] > 100.0
    assert res["collection_trucks_needed"] >= 10
