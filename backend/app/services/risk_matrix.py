"""Composite multi-domain risk matrix calculator for Hyderabad zones."""

from __future__ import annotations

from typing import Any


def compute_zone_risk_matrix(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    """Compute weighted 0-100 risk score per zone across traffic, flood, AQI, and energy."""
    rows: list[dict[str, Any]] = []
    for z in snapshot.get("zones", []):
        t_score = min(100.0, z["traffic"]["congestion_index"])
        f_score = min(100.0, z["flood"]["waterlogging_depth_cm"] * 2.5)
        p_score = min(100.0, z["pollution"]["aqi"] / 3.0)
        e_score = min(100.0, z["energy"]["load_factor"] * 95.0)
        composite = round(t_score * 0.28 + f_score * 0.30 + p_score * 0.24 + e_score * 0.18, 1)
        grade = "critical" if composite >= 75 else "high" if composite >= 55 else "moderate" if composite >= 35 else "low"
        rows.append({
            "code": z["code"],
            "name": z["name"],
            "composite_risk": composite,
            "grade": grade,
            "components": {
                "traffic": round(t_score, 1),
                "flood": round(f_score, 1),
                "pollution": round(p_score, 1),
                "energy": round(e_score, 1),
            },
            "data_source": "SIMULATED",
        })
    rows.sort(key=lambda r: r["composite_risk"], reverse=True)
    return rows
