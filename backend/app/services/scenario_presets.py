"""Curated Hyderabad urban planning simulation presets."""

from __future__ import annotations

SCENARIO_PRESETS: list[dict] = [
    {
        "id": "monsoon_cloudburst",
        "name": "Monsoon Cloudburst (+80% Rain)",
        "description": "Heavy storm stress test across low-elevation drainage basins.",
        "rainfall_multiplier": 1.8,
        "vehicle_multiplier": 1.1,
        "population_multiplier": 1.0,
        "energy_multiplier": 1.05,
        "emission_multiplier": 0.9,
    },
    {
        "id": "peak_it_rush",
        "name": "Peak IT Corridor Rush (+45% Vehicles)",
        "description": "Simulates simultaneous shift release in HITEC City, Gachibowli, and Madhapur.",
        "rainfall_multiplier": 1.0,
        "vehicle_multiplier": 1.45,
        "population_multiplier": 1.15,
        "energy_multiplier": 1.12,
        "emission_multiplier": 1.35,
    },
    {
        "id": "green_ev_transition",
        "name": "Green EV Transition (-40% Emissions)",
        "description": "Models wide electric mobility adoption reducing particulate emissions.",
        "rainfall_multiplier": 1.0,
        "vehicle_multiplier": 1.0,
        "population_multiplier": 1.05,
        "energy_multiplier": 1.18,
        "emission_multiplier": 0.6,
    },
    {
        "id": "heatwave_grid_stress",
        "name": "Summer Heatwave (+35% Energy Load)",
        "description": "Evaluates cooling demand surges on substations during extreme heat.",
        "rainfall_multiplier": 0.1,
        "vehicle_multiplier": 0.95,
        "population_multiplier": 1.0,
        "energy_multiplier": 1.35,
        "emission_multiplier": 1.1,
    },
]


def list_scenario_presets() -> list[dict]:
    return list(SCENARIO_PRESETS)
