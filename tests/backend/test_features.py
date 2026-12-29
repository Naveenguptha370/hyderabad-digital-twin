"""Tests for ML feature engineering transforms."""

from app.ml.features import (
    build_energy_features,
    build_flood_features,
    build_pollution_features,
    build_traffic_features,
    cyclical_time_features,
)


def test_feature_vector_dimensions():
    assert len(cyclical_time_features(9, 2)) == 5
    assert len(build_traffic_features(9, 2, 1200, 4.0, 0.85, 200000)) == 9
    assert len(build_flood_features(10.0, 35.0, 520.0, 0.5, 0.8, 12.0)) == 7
    assert len(build_pollution_features(18, 1, 1500, 0.0, 8.0, 31.0, 14.0, 0.85)) == 11
    assert len(build_energy_features(14, 3, 34.0, 0.0, 210000, 220.0)) == 9
