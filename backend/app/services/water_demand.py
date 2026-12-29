"""Daily municipal water demand estimator per zone."""

from __future__ import annotations


def estimate_water_demand_mld(population: int, temperature_c: float = 30.0) -> dict:
    """Estimate daily water requirement in megaliters/day (MLD)."""
    base_lpcd = 135.0  # standard urban liters per capita per day
    heat_bonus = max(0.0, (temperature_c - 28.0) * 2.2)
    mld = round((max(0, population) * (base_lpcd + heat_bonus)) / 1_000_000.0, 2)
    return {"population": population, "demand_mld": mld, "lpcd_used": round(base_lpcd + heat_bonus, 1), "data_source": "SIMULATED"}
