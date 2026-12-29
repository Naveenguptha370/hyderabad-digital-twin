"""EV charging hub demand and grid headroom estimator."""

from __future__ import annotations


def estimate_ev_station_needs(vehicle_count: int, ev_share: float, available_headroom_mw: float) -> dict:
    """Estimate required fast chargers and feasibility within existing substation headroom."""
    ev_vehicles = int(round(max(0, vehicle_count) * max(0.0, min(1.0, ev_share))))
    chargers_needed = max(1, int((ev_vehicles + 34) // 35)) if ev_vehicles > 0 else 0
    required_mw = round(chargers_needed * 0.05, 2)
    feasible = required_mw <= max(0.0, available_headroom_mw)
    return {
        "ev_vehicles": ev_vehicles,
        "recommended_fast_chargers": chargers_needed,
        "required_mw": required_mw,
        "grid_headroom_mw": round(max(0.0, available_headroom_mw), 2),
        "feasible_without_upgrade": feasible,
        "data_source": "PREDICTED",
    }
