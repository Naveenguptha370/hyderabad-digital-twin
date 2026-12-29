"""Commercial corridor parking saturation and cruising delay estimator."""

from __future__ import annotations


def estimate_parking_saturation(occupied_slots: int, total_slots: int) -> dict:
    """Compute parking occupancy ratio and estimated search delay in minutes."""
    cap = max(1, int(total_slots))
    occ = max(0, min(cap, int(occupied_slots)))
    ratio = round(occ / cap, 3)
    delay = round(0.5 + (ratio ** 3) * 14.0, 1)
    status = "full" if ratio >= 0.92 else "busy" if ratio >= 0.72 else "available"
    return {"occupancy_ratio": ratio, "estimated_search_min": delay, "status": status, "data_source": "SIMULATED"}
