"""Rooftop rainwater harvesting volume estimator."""

from __future__ import annotations


def estimate_rainwater_harvest_liters(roof_area_sqm: float, rainfall_mm: float, runoff_coeff: float = 0.85) -> dict:
    """Calculate capturable liters from roof area and rainfall depth."""
    liters = round(max(0.0, roof_area_sqm) * max(0.0, rainfall_mm) * max(0.1, min(1.0, runoff_coeff)), 1)
    return {"roof_area_sqm": roof_area_sqm, "rainfall_mm": rainfall_mm, "captured_liters": liters, "data_source": "PREDICTED"}
