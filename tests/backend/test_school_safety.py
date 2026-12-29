"""Unit tests for school-zone safety score."""

from app.services.school_safety import compute_school_safety_score


def test_school_safety_penalizes_speed_and_pollution():
    safe = compute_school_safety_score(25.0, 20.0, 55.0)
    risky = compute_school_safety_score(85.0, 52.0, 210.0)
    assert safe["safety_score"] > risky["safety_score"]
