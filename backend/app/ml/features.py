"""Feature engineering utilities for Scikit-learn smart-city models."""

from __future__ import annotations

import math
from typing import Any

import numpy as np


def cyclical_time_features(hour: int, day_of_week: int) -> list[float]:
    """Encode hour-of-day and day-of-week cyclically using sin/cos transforms."""
    hour_angle = 2.0 * math.pi * (hour % 24) / 24.0
    dow_angle = 2.0 * math.pi * (day_of_week % 7) / 7.0
    is_weekend = 1.0 if day_of_week >= 5 else 0.0
    return [
        math.sin(hour_angle),
        math.cos(hour_angle),
        math.sin(dow_angle),
        math.cos(dow_angle),
        is_weekend,
    ]


def build_traffic_features(
    hour: int,
    day_of_week: int,
    vehicle_count: float,
    rainfall_mm_hr: float,
    road_density: float,
    population: float,
) -> list[float]:
    return [
        *cyclical_time_features(hour, day_of_week),
        float(vehicle_count),
        float(rainfall_mm_hr),
        float(road_density),
        float(population) / 100_000.0,
    ]


def build_flood_features(
    rainfall_mm_hr: float,
    cumulative_6h_mm: float,
    elevation_m: float,
    drainage_capacity: float,
    road_density: float,
    green_cover_pct: float,
) -> list[float]:
    runoff_ratio = (cumulative_6h_mm + rainfall_mm_hr) / max(0.25, drainage_capacity * 50.0)
    imperviousness = 1.0 - max(0.0, min(0.95, green_cover_pct / 100.0))
    return [
        float(rainfall_mm_hr),
        float(cumulative_6h_mm),
        float(elevation_m),
        float(drainage_capacity),
        float(road_density),
        imperviousness,
        runoff_ratio,
    ]


def build_pollution_features(
    hour: int,
    day_of_week: int,
    vehicle_count: float,
    rainfall_mm_hr: float,
    wind_speed_kmph: float,
    temperature_c: float,
    green_cover_pct: float,
    road_density: float,
) -> list[float]:
    return [
        *cyclical_time_features(hour, day_of_week),
        float(vehicle_count),
        float(rainfall_mm_hr),
        float(wind_speed_kmph),
        float(temperature_c),
        float(green_cover_pct) / 100.0,
        float(road_density),
    ]


def build_energy_features(
    hour: int,
    day_of_week: int,
    temperature_c: float,
    rainfall_mm_hr: float,
    population: float,
    base_energy_mw: float,
) -> list[float]:
    return [
        *cyclical_time_features(hour, day_of_week),
        float(temperature_c),
        float(rainfall_mm_hr),
        float(population) / 100_000.0,
        float(base_energy_mw),
    ]


def ensemble_uncertainty(model: Any, x_row: np.ndarray) -> float:
    """Compute prediction standard deviation across tree estimators when available."""
    estimators = getattr(model, "estimators_", None)
    if not estimators:
        return 0.0
    preds = []
    for est in estimators:
        if hasattr(est, "predict"):
            preds.append(float(est.predict(x_row)[0]))
    if len(preds) < 2:
        return 0.0
    return float(np.std(preds))
