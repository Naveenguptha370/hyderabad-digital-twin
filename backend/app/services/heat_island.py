"""Urban Heat Island (UHI) intensity estimator for Hyderabad zones."""

from __future__ import annotations


def compute_uhi_index(temperature_c: float, green_cover_pct: float, road_density: float) -> dict:
    """Estimate localized heat-island intensity score (0-100) and cooling deficit."""
    green_mitigation = min(35.0, max(0.0, green_cover_pct) * 0.9)
    built_heat = max(0.0, road_density) * 32.0
    temp_component = max(0.0, (temperature_c - 22.0) * 3.1)
    score = round(max(0.0, min(100.0, temp_component + built_heat - green_mitigation)), 1)
    tier = "severe" if score >= 70 else "elevated" if score >= 45 else "moderate" if score >= 25 else "cool"
    return {
        "uhi_score": score,
        "tier": tier,
        "estimated_temp_delta_c": round(score * 0.055, 2),
        "data_source": "PREDICTED",
    }
