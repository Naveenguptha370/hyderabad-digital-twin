"""Municipal solid-waste generation and collection fleet estimator."""

from __future__ import annotations


def estimate_daily_waste(population: int, commercial_factor: float = 1.15) -> dict:
    """Estimate daily solid waste in metric tons and required collection trucks."""
    kg_per_capita = 0.48
    tons = round((max(0, population) * kg_per_capita * max(0.8, commercial_factor)) / 1000.0, 2)
    trucks = max(1, int((tons + 7.9) // 8)) if tons > 0 else 0
    return {"waste_tons_per_day": tons, "collection_trucks_needed": trucks, "data_source": "SIMULATED"}
