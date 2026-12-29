"""Urban forestry and cooling-corridor prioritization helper."""

from __future__ import annotations


def recommend_green_corridors(zones: list[dict], target_green_pct: float = 25.0) -> list[dict]:
    """Rank zones needing additional tree canopy to meet target green cover."""
    ranked = []
    for z in zones:
        deficit = max(0.0, target_green_pct - float(z.get("green_cover_pct", 0.0)))
        if deficit > 0:
            ranked.append({
                "code": z["code"],
                "name": z["name"],
                "current_green_pct": z["green_cover_pct"],
                "target_green_pct": target_green_pct,
                "deficit_pct": round(deficit, 1),
                "estimated_trees_needed": int(round(deficit * 450)),
                "data_source": "PREDICTED",
            })
    ranked.sort(key=lambda item: item["deficit_pct"], reverse=True)
    return ranked
