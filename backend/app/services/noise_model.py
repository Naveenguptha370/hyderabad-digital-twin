"""Traffic corridor ambient noise level estimator in dB(A)."""

from __future__ import annotations

import math


def estimate_traffic_noise_dba(vehicle_count: int, avg_speed_kmph: float) -> dict:
    """Approximate corridor noise exposure from vehicle flow and average speed."""
    flow = max(1, int(vehicle_count))
    speed = max(5.0, float(avg_speed_kmph))
    dba = round(min(92.0, 36.0 + 9.5 * math.log10(flow) + 0.14 * speed), 1)
    status = "excessive" if dba >= 72 else "elevated" if dba >= 62 else "acceptable"
    return {"noise_dba": dba, "status": status, "data_source": "PREDICTED"}
