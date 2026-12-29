"""Safe-routes-to-school risk score estimator."""

from __future__ import annotations


def compute_school_safety_score(congestion_index: float, avg_speed_kmph: float, aqi: float) -> dict:
    """Score safety (0-100, higher is safer) around school zones."""
    speed_penalty = max(0.0, (avg_speed_kmph - 25.0) * 1.4)
    cong_penalty = min(30.0, max(0.0, congestion_index) * 0.25)
    air_penalty = min(35.0, max(0.0, aqi - 60.0) * 0.18)
    score = round(max(0.0, min(100.0, 100.0 - speed_penalty - cong_penalty - air_penalty)), 1)
    band = "safe" if score >= 70 else "caution" if score >= 45 else "elevated_risk"
    return {"safety_score": score, "band": band, "data_source": "PREDICTED"}
