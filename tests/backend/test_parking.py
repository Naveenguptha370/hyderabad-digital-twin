"""Unit tests for parking saturation estimator."""

from app.services.parking import estimate_parking_saturation


def test_parking_saturation_statuses():
    assert estimate_parking_saturation(95, 100)["status"] == "full"
    assert estimate_parking_saturation(40, 100)["status"] == "available"
