"""Electric bus fleet allocation helper proportional to zone congestion."""

from __future__ import annotations


def allocate_electric_buses(zones: list[dict], total_buses: int) -> list[dict]:
    """Distribute electric buses across zones weighted by congestion index."""
    if not zones or total_buses <= 0:
        return []
    weights = [max(1.0, float(z["traffic"]["congestion_index"])) for z in zones]
    total_w = sum(weights)
    allocations = [int(round((w / total_w) * total_buses)) for w in weights]
    return [
        {"code": z["code"], "name": z["name"], "allocated_buses": count, "data_source": "PREDICTED"}
        for z, count in zip(zones, allocations)
    ]
