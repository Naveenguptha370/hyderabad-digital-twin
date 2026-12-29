"""Unit tests for cooling center planner."""

from app.services.cooling_centers import plan_cooling_centers


def test_cooling_centers_increase_with_uhi():
    cool = plan_cooling_centers(200_000, 20.0)
    hot = plan_cooling_centers(200_000, 72.0)
    assert hot["recommended_centers"] > cool["recommended_centers"]
