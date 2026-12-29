"""Public transit modal-shift impact estimator for congestion and PM2.5."""

from __future__ import annotations


def simulate_transit_shift(congestion_index: float, pm25: float, shift_pct: float) -> dict:
    """Estimate congestion and PM2.5 reduction from shifting private commuters to transit."""
    pct = max(0.0, min(50.0, float(shift_pct)))
    cong_after = round(max(5.0, congestion_index * (1.0 - pct * 0.0085)), 1)
    pm25_after = round(max(10.0, pm25 * (1.0 - pct * 0.0072)), 1)
    return {
        "shift_pct": pct,
        "congestion_before": round(congestion_index, 1),
        "congestion_after": cong_after,
        "pm25_before": round(pm25, 1),
        "pm25_after": pm25_after,
        "data_source": "PREDICTED",
    }
