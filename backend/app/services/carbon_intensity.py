"""Electricity grid carbon intensity estimator."""

from __future__ import annotations


def compute_grid_carbon_intensity(renewable_ratio: float, base_thermal_gco2_kwh: float = 780.0) -> dict:
    """Estimate grams of CO2 per kWh given renewable electricity share."""
    ren = max(0.0, min(1.0, float(renewable_ratio)))
    intensity = round(base_thermal_gco2_kwh * (1.0 - ren), 1)
    tier = "clean" if intensity <= 350 else "moderate" if intensity <= 580 else "carbon_intensive"
    return {"gco2_per_kwh": intensity, "renewable_ratio": round(ren, 3), "tier": tier, "data_source": "PREDICTED"}
