"""Stormwater drainage mitigation and pump-deployment priority planner."""

from __future__ import annotations

from typing import Any


def plan_flood_mitigation(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    """Rank Hyderabad zones for mobile pump deployment and culvert clearance."""
    plans: list[dict[str, Any]] = []
    for z in snapshot.get("zones", []):
        fl = z["flood"]
        score = round(
            min(
                100.0,
                fl["waterlogging_depth_cm"] * 2.2
                + fl["drainage_load_ratio"] * 35.0
                + max(0.0, (550.0 - z["elevation_m"]) * 0.4),
            ),
            1,
        )
        pumps = 4 if score >= 75 else 2 if score >= 50 else 1 if score >= 30 else 0
        plans.append({
            "zone_code": z["code"],
            "zone_name": z["name"],
            "vulnerability_score": score,
            "recommended_pumps": pumps,
            "drainage_capacity": z["drainage_capacity"],
            "elevation_m": z["elevation_m"],
            "priority": "critical" if score >= 75 else "high" if score >= 50 else "moderate" if score >= 30 else "low",
            "data_source": "PREDICTED",
        })
    plans.sort(key=lambda item: item["vulnerability_score"], reverse=True)
    return plans
