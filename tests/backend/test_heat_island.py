"""Unit tests for Urban Heat Island estimator."""

from app.services.heat_island import compute_uhi_index


def test_uhi_higher_for_dense_low_green_zones():
    dense = compute_uhi_index(36.0, 9.0, 0.94)
    green = compute_uhi_index(36.0, 35.0, 0.72)
    assert dense["uhi_score"] > green["uhi_score"]
    assert dense["data_source"] == "PREDICTED"
