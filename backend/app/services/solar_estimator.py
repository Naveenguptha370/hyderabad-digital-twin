"""Rooftop solar expansion potential and CO2 offset estimator."""

from __future__ import annotations

from typing import Any


def estimate_solar_upside(demand_mw: float, current_solar_mw: float, target_ratio: float = 0.30) -> dict[str, Any]:
    """Estimate additional MW needed to hit target solar share and annual CO2 avoided."""
    target_mw = max(0.0, demand_mw * target_ratio)
    gap_mw = max(0.0, target_mw - current_solar_mw)
    # Approximate 1,450 MWh/MW-year * 0.72 tCO2/MWh grid factor
    annual_co2_tons = round(gap_mw * 1450.0 * 0.72, 1)
    return {
        "demand_mw": round(demand_mw, 2),
        "current_solar_mw": round(current_solar_mw, 2),
        "target_solar_mw": round(target_mw, 2),
        "additional_solar_mw": round(gap_mw, 2),
        "estimated_annual_co2_offset_tons": annual_co2_tons,
        "data_source": "PREDICTED",
    }
