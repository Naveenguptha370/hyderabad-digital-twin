"""Unit tests for bike lane impact estimator."""

from app.services.bike_lanes import estimate_bike_lane_impact


def test_bike_lane_impact_scales_with_length():
    short = estimate_bike_lane_impact(5.0, 10000)
    long = estimate_bike_lane_impact(20.0, 10000)
    assert long["estimated_daily_cyclists"] > short["estimated_daily_cyclists"]
