"""Unit tests for walkability index."""

from app.services.walkability import compute_walkability_index


def test_walkability_favors_greener_cleaner_zones():
    good = compute_walkability_index(35.0, 30.0, 65.0)
    poor = compute_walkability_index(9.0, 88.0, 220.0)
    assert good["walkability_score"] > poor["walkability_score"]
