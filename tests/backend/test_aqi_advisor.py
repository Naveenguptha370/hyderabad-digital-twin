"""Unit tests for AQI health advisory classifier."""

from app.services.aqi_advisor import classify_aqi_advisory


def test_classify_aqi_advisory_tiers():
    assert classify_aqi_advisory(55)["category"] == "Satisfactory"
    assert classify_aqi_advisory(140)["category"] == "Moderate"
    assert classify_aqi_advisory(230)["category"] == "Poor"
    assert classify_aqi_advisory(340)["risk"] == "critical"
