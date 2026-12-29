"""Smart energy peak-shaving and solar expansion advisor."""

from __future__ import annotations

from typing import Any


def recommend_energy_actions(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    """Prioritize demand-response and solar recommendations per Hyderabad zone."""
    recommendations: list[dict[str, Any]] = []
    for z in snapshot.get("zones", []):
        en = z["energy"]
        load = en["load_factor"]
        ren = en["renewable_ratio"]
        if load >= 0.80:
            priority = "high" if load >= 0.90 else "medium"
            shave_mw = round(en["demand_mw"] * (0.12 if priority == "high" else 0.08), 1)
            recommendations.append({
                "zone_code": z["code"],
                "zone_name": z["name"],
                "priority": priority,
                "action": "peak_shaving",
                "target_reduction_mw": shave_mw,
                "rationale": f"Load factor at {round(load * 100)}% with {round(ren * 100)}% renewable share.",
                "data_source": "PREDICTED",
            })
        elif ren < 0.22:
            recommendations.append({
                "zone_code": z["code"],
                "zone_name": z["name"],
                "priority": "low",
                "action": "rooftop_solar_expansion",
                "target_reduction_mw": round(en["demand_mw"] * 0.06, 1),
                "rationale": f"Renewable ratio ({round(ren * 100)}%) below 22% target.",
                "data_source": "PREDICTED",
            })
    order = {"high": 0, "medium": 1, "low": 2}
    recommendations.sort(key=lambda r: (order[r["priority"]], -r["target_reduction_mw"]))
    return recommendations
