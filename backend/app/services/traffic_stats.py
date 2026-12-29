"""Traffic corridor efficiency and bottleneck summary statistics."""

from __future__ import annotations

from typing import Any


def summarize_corridor_stats(zones: list[dict[str, Any]]) -> dict[str, Any]:
    """Compute city-wide vehicle totals, average speed, and bottleneck count."""
    if not zones:
        return {"total_vehicles": 0, "avg_speed_kmph": 0.0, "bottleneck_count": 0, "worst_zone": None, "data_source": "SIMULATED"}
    total_veh = sum(z["traffic"]["vehicle_count"] for z in zones)
    avg_speed = round(sum(z["traffic"]["avg_speed_kmph"] for z in zones) / len(zones), 1)
    bottlenecks = [z for z in zones if z["traffic"]["congestion_index"] >= 70]
    worst = max(zones, key=lambda z: z["traffic"]["congestion_index"])
    return {
        "total_vehicles": int(total_veh),
        "avg_speed_kmph": avg_speed,
        "bottleneck_count": len(bottlenecks),
        "worst_zone": worst["code"],
        "data_source": "SIMULATED",
    }
