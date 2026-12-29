"""CPCB-inspired air-quality category and public health advisory helper."""

from __future__ import annotations

from typing import Any


def classify_aqi_advisory(aqi: float) -> dict[str, Any]:
    """Return category, risk tier, and citizen guidance for a numeric AQI value."""
    val = max(0.0, float(aqi))
    if val >= 300:
        return {"category": "Severe", "risk": "critical", "guidance": "Avoid outdoor exertion; issue urgent particulate alert.", "data_source": "SIMULATED"}
    if val >= 200:
        return {"category": "Poor", "risk": "high", "guidance": "Limit prolonged outdoor activity, especially for sensitive groups.", "data_source": "SIMULATED"}
    if val >= 100:
        return {"category": "Moderate", "risk": "moderate", "guidance": "Acceptable air quality with mild sensitivity risk near traffic corridors.", "data_source": "SIMULATED"}
    return {"category": "Satisfactory", "risk": "low", "guidance": "Normal outdoor activities are safe.", "data_source": "SIMULATED"}
