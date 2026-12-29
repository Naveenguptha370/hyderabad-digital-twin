"""Explainable AI feature-importance helpers for Scikit-learn tree models."""

from __future__ import annotations

from typing import Any

TRAFFIC_FEATURE_NAMES = [
    "hour_sin", "hour_cos", "dow_sin", "dow_cos", "is_weekend",
    "vehicle_count", "rainfall_mm_hr", "road_density", "population_100k",
]
FLOOD_FEATURE_NAMES = [
    "rainfall_mm_hr", "cumulative_6h_mm", "elevation_m",
    "drainage_capacity", "road_density", "imperviousness", "runoff_ratio",
]
POLLUTION_FEATURE_NAMES = [
    "hour_sin", "hour_cos", "dow_sin", "dow_cos", "is_weekend",
    "vehicle_count", "rainfall_mm_hr", "wind_speed_kmph",
    "temperature_c", "green_cover_ratio", "road_density",
]
ENERGY_FEATURE_NAMES = [
    "hour_sin", "hour_cos", "dow_sin", "dow_cos", "is_weekend",
    "temperature_c", "rainfall_mm_hr", "population_100k", "base_energy_mw",
]


def extract_feature_importances(estimator: Any, feature_names: list[str]) -> list[dict[str, Any]]:
    """Return sorted normalized feature importance rankings from a trained tree model."""
    importances = getattr(estimator, "feature_importances_", None)
    if importances is None:
        return []
    pairs = [
        {"feature": name, "importance": round(float(score), 4)}
        for name, score in zip(feature_names, importances)
    ]
    pairs.sort(key=lambda item: item["importance"], reverse=True)
    return pairs
