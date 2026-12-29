"""Threshold-based smart-city alert engine derived from latest SQLite telemetry."""

from __future__ import annotations

from typing import Any


def evaluate_city_alerts(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    """Generate prioritized operational alerts with explicit SIMULATED provenance."""
    alerts: list[dict[str, Any]] = []
    for zone in snapshot.get("zones", []):
        name = zone["name"]
        code = zone["code"]
        cong = zone["traffic"]["congestion_index"]
        depth = zone["flood"]["waterlogging_depth_cm"]
        aqi = zone["pollution"]["aqi"]
        load = zone["energy"]["load_factor"]

        if cong >= 78:
            alerts.append({
                "zone_code": code,
                "zone_name": name,
                "domain": "traffic",
                "severity": "critical" if cong >= 86 else "high",
                "message": f"Heavy congestion ({cong}/100) detected in {name}.",
                "metric_value": cong,
                "data_source": "SIMULATED",
            })
        if depth >= 15.0:
            alerts.append({
                "zone_code": code,
                "zone_name": name,
                "domain": "flood",
                "severity": "critical" if depth >= 28.0 else "high",
                "message": f"Elevated waterlogging risk ({depth} cm) in {name}.",
                "metric_value": depth,
                "data_source": "SIMULATED",
            })
        if aqi >= 150:
            alerts.append({
                "zone_code": code,
                "zone_name": name,
                "domain": "pollution",
                "severity": "critical" if aqi >= 240 else "high",
                "message": f"Poor air quality (AQI {aqi}) in {name}.",
                "metric_value": aqi,
                "data_source": "SIMULATED",
            })
        if load >= 0.85:
            alerts.append({
                "zone_code": code,
                "zone_name": name,
                "domain": "energy",
                "severity": "critical" if load >= 0.95 else "high",
                "message": f"High grid load ({round(load * 100)}%) in {name}.",
                "metric_value": round(load, 3),
                "data_source": "SIMULATED",
            })

    rank = {"critical": 0, "high": 1, "moderate": 2, "low": 3}
    alerts.sort(key=lambda item: (rank.get(item["severity"], 9), item["zone_code"]))
    return alerts
