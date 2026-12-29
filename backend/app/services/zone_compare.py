"""Zone comparison helper for side-by-side urban analytics."""

from __future__ import annotations

from typing import Any


def compare_zones(snapshot: dict[str, Any], zone_codes: list[str]) -> dict[str, Any]:
    """Return normalized side-by-side comparison metrics for requested Hyderabad zones."""
    wanted = {code.strip().upper() for code in zone_codes if code.strip()}
    selected = [z for z in snapshot.get("zones", []) if z["code"] in wanted]
    if not selected:
        raise ValueError("No matching city zones found for comparison.")

    return {
        "data_source": "SIMULATED",
        "compared_count": len(selected),
        "zones": [
            {
                "code": z["code"],
                "name": z["name"],
                "category": z["category"],
                "population": z["population"],
                "elevation_m": z["elevation_m"],
                "green_cover_pct": z["green_cover_pct"],
                "congestion_index": z["traffic"]["congestion_index"],
                "waterlogging_depth_cm": z["flood"]["waterlogging_depth_cm"],
                "aqi": z["pollution"]["aqi"],
                "demand_mw": z["energy"]["demand_mw"],
            }
            for z in selected
        ],
    }
