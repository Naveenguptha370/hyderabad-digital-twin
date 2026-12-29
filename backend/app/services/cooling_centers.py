"""Heatwave cooling-center capacity planner per Hyderabad zone."""

from __future__ import annotations


def plan_cooling_centers(population: int, uhi_score: float) -> dict:
    """Estimate recommended public cooling centers based on population and UHI score."""
    if uhi_score < 35:
        centers = 1
    elif uhi_score < 55:
        centers = max(2, int(round(population / 90_000)))
    else:
        centers = max(3, int(round(population / 55_000)))
    return {"population": population, "uhi_score": uhi_score, "recommended_centers": centers, "data_source": "PREDICTED"}
