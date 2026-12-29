"""Emergency response coverage and SLA compliance analyzer."""

from __future__ import annotations

from typing import Any

from app.services.routing import compute_shortest_route


def analyze_emergency_coverage(
    origin_stations: list[str],
    target_zones: list[str],
    sla_minutes: float = 15.0,
) -> dict[str, Any]:
    """Compute best priority ETA from available stations to each target zone."""
    rows: list[dict[str, Any]] = []
    within_sla = 0
    for target in target_zones:
        best_eta = None
        best_origin = None
        for origin in origin_stations:
            route = compute_shortest_route(origin, target)
            if route["reachable"]:
                eta = route["priority_eta_minutes"]
                if best_eta is None or eta < best_eta:
                    best_eta = eta
                    best_origin = origin
        met = bool(best_eta is not None and best_eta <= sla_minutes)
        if met:
            within_sla += 1
        rows.append({
            "zone_code": target,
            "nearest_station_zone": best_origin,
            "best_priority_eta_min": best_eta,
            "sla_met": met,
        })
    return {
        "sla_minutes": sla_minutes,
        "covered_count": within_sla,
        "total_zones": len(target_zones),
        "coverage_pct": round((within_sla / max(1, len(target_zones))) * 100.0, 1),
        "zones": rows,
        "data_source": "SIMULATED",
    }
