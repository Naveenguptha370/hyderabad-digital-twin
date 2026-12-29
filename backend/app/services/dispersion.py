"""Wind-dilution PM2.5 dispersion estimator."""

from __future__ import annotations


def estimate_wind_dispersed_pm25(pm25: float, wind_speed_kmph: float, rainfall_mm_hr: float = 0.0) -> dict:
    """Estimate adjusted PM2.5 after wind dispersion and wet deposition from rain."""
    dilution = 1.0 / (1.0 + max(0.0, wind_speed_kmph - 6.0) * 0.035)
    washout = max(0.55, 1.0 - max(0.0, rainfall_mm_hr) * 0.015)
    adjusted = round(max(5.0, pm25 * dilution * washout), 1)
    return {"baseline_pm25": round(pm25, 1), "adjusted_pm25": adjusted, "washout_factor": round(washout, 3), "data_source": "PREDICTED"}
