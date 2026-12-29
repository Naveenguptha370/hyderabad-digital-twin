"""Deterministic Z-score anomaly detection across zone telemetry series."""

from __future__ import annotations

import math
from typing import Any


def detect_zscore_anomalies(
    values: list[float],
    threshold: float = 2.0,
) -> list[dict[str, Any]]:
    """Flag numeric observations whose absolute Z-score exceeds threshold."""
    if len(values) < 3:
        return []
    mean = sum(values) / len(values)
    variance = sum((v - mean) ** 2 for v in values) / len(values)
    std = math.sqrt(variance)
    if std < 1e-9:
        return []

    anomalies: list[dict[str, Any]] = []
    for idx, val in enumerate(values):
        z = (val - mean) / std
        if abs(z) >= threshold:
            anomalies.append(
                {
                    "index": idx,
                    "value": round(float(val), 2),
                    "z_score": round(float(z), 2),
                    "direction": "spike" if z > 0 else "drop",
                    "data_source": "SIMULATED",
                }
            )
    return anomalies
