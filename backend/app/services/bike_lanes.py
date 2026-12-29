"""Protected cycling-lane adoption and emissions reduction estimator."""

from __future__ import annotations


def estimate_bike_lane_impact(lane_km: float, daily_commuters: int) -> dict:
    """Estimate daily cyclists shifted and CO2 avoided from new protected bike lanes."""
    km = max(0.0, float(lane_km))
    riders = int(round(max(0, daily_commuters) * min(0.18, km * 0.008)))
    co2_kg_day = round(riders * 4.2 * 0.19, 2)
    return {"lane_km": km, "estimated_daily_cyclists": riders, "co2_avoided_kg_day": co2_kg_day, "data_source": "PREDICTED"}
