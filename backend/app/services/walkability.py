"""Composite pedestrian walkability index for Hyderabad neighborhoods."""

from __future__ import annotations


def compute_walkability_index(green_cover_pct: float, congestion_index: float, aqi: float) -> dict:
    """Score neighborhood walkability from 0 (poor) to 100 (excellent)."""
    green_pts = min(40.0, max(0.0, green_cover_pct) * 1.15)
    traffic_pts = max(0.0, 30.0 * (1.0 - min(100.0, congestion_index) / 110.0))
    air_pts = max(0.0, 30.0 * (1.0 - min(300.0, aqi) / 320.0))
    score = round(min(100.0, green_pts + traffic_pts + air_pts), 1)
    grade = "A" if score >= 75 else "B" if score >= 58 else "C" if score >= 40 else "D"
    return {"walkability_score": score, "grade": grade, "data_source": "PREDICTED"}
