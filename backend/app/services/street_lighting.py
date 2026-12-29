"""Smart LED adaptive street-lighting energy savings estimator."""

from __future__ import annotations


def estimate_lighting_savings(lamp_count: int, dimming_pct: float = 35.0, hours_per_night: float = 10.5) -> dict:
    """Estimate nightly kWh saved using adaptive dimming on 90W smart LED luminaires."""
    lamps = max(0, int(lamp_count))
    dim = max(0.0, min(70.0, float(dimming_pct))) / 100.0
    baseline_kwh = lamps * 0.09 * hours_per_night
    saved_kwh = round(baseline_kwh * dim, 2)
    return {"lamp_count": lamps, "baseline_kwh_night": round(baseline_kwh, 2), "saved_kwh_night": saved_kwh, "data_source": "PREDICTED"}
