"""IMD-inspired hourly rainfall intensity classifier."""

from __future__ import annotations


def classify_rainfall_intensity(mm_per_hour: float) -> str:
    """Classify hourly rainfall rate in mm/hr."""
    val = max(0.0, float(mm_per_hour))
    if val >= 50.0:
        return "cloudburst"
    if val >= 25.0:
        return "very_heavy"
    if val >= 10.0:
        return "heavy"
    if val >= 2.5:
        return "moderate"
    if val > 0.0:
        return "light"
    return "dry"
