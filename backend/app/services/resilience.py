"""Multi-hazard urban resilience score calculator."""

from __future__ import annotations


def compute_resilience_score(elevation_m: float, drainage_capacity: float, green_cover_pct: float, renewable_ratio: float) -> dict:
    """Score structural resilience from 0-100 across flood, heat, and energy factors."""
    elev_pts = min(25.0, max(0.0, (elevation_m - 490.0) * 0.25))
    drain_pts = min(30.0, max(0.0, drainage_capacity * 32.0))
    green_pts = min(25.0, max(0.0, green_cover_pct * 0.72))
    ren_pts = min(20.0, max(0.0, renewable_ratio * 28.0))
    score = round(min(100.0, elev_pts + drain_pts + green_pts + ren_pts), 1)
    rating = "strong" if score >= 72 else "moderate" if score >= 50 else "vulnerable"
    return {"resilience_score": score, "rating": rating, "data_source": "PREDICTED"}
