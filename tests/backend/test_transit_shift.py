"""Unit tests for public transit modal-shift estimator."""

from app.services.transit_shift import simulate_transit_shift


def test_transit_shift_reduces_congestion_and_pm25():
    res = simulate_transit_shift(80.0, 95.0, 25.0)
    assert res["congestion_after"] < 80.0
    assert res["pm25_after"] < 95.0
    assert res["data_source"] == "PREDICTED"
