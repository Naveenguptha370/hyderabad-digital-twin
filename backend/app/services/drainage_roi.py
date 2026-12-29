"""Stormwater drainage capacity upgrade benefit estimator."""

from __future__ import annotations


def estimate_drainage_upgrade(current_depth_cm: float, current_capacity: float, upgrade_pct: float) -> dict:
    """Estimate waterlogging depth reduction after expanding drainage capacity."""
    pct = max(0.0, min(100.0, float(upgrade_pct)))
    new_cap = round(min(1.0, current_capacity * (1.0 + pct / 100.0)), 3)
    ratio = current_capacity / max(0.1, new_cap)
    projected_depth = round(max(0.0, current_depth_cm * (ratio ** 1.35)), 2)
    return {
        "current_capacity": round(current_capacity, 3),
        "upgraded_capacity": new_cap,
        "current_depth_cm": round(current_depth_cm, 2),
        "projected_depth_cm": projected_depth,
        "depth_reduction_cm": round(max(0.0, current_depth_cm - projected_depth), 2),
        "data_source": "PREDICTED",
    }
