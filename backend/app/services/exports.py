"""CSV report export helpers for Hyderabad Digital Twin telemetry snapshots."""

from __future__ import annotations

import csv
import io
from typing import Any


def snapshot_to_csv(snapshot: dict[str, Any], domain: str) -> str:
    """Serialize latest per-zone metrics for a domain to RFC-4180 CSV text."""
    domain = domain.lower()
    if domain not in {"traffic", "flood", "pollution", "energy"}:
        raise ValueError(f"Unsupported export domain: {domain}")

    buf = io.StringIO()
    writer = csv.writer(buf)

    if domain == "traffic":
        writer.writerow(["zone_code", "zone_name", "vehicle_count", "avg_speed_kmph", "congestion_index", "data_source"])
        for z in snapshot.get("zones", []):
            t = z["traffic"]
            writer.writerow([z["code"], z["name"], t["vehicle_count"], t["avg_speed_kmph"], t["congestion_index"], t["data_source"]])
    elif domain == "flood":
        writer.writerow(["zone_code", "zone_name", "rainfall_mm_hr", "cumulative_6h_mm", "drainage_load_ratio", "waterlogging_depth_cm", "flood_risk_level", "data_source"])
        for z in snapshot.get("zones", []):
            f = z["flood"]
            writer.writerow([z["code"], z["name"], f["rainfall_mm_hr"], f["cumulative_6h_mm"], f["drainage_load_ratio"], f["waterlogging_depth_cm"], f["flood_risk_level"], f["data_source"]])
    elif domain == "pollution":
        writer.writerow(["zone_code", "zone_name", "pm25", "pm10", "no2", "aqi", "wind_speed_kmph", "data_source"])
        for z in snapshot.get("zones", []):
            p = z["pollution"]
            writer.writerow([z["code"], z["name"], p["pm25"], p["pm10"], p["no2"], p["aqi"], p["wind_speed_kmph"], p["data_source"]])
    else:
        writer.writerow(["zone_code", "zone_name", "demand_mw", "peak_capacity_mw", "solar_mw", "renewable_ratio", "load_factor", "data_source"])
        for z in snapshot.get("zones", []):
            e = z["energy"]
            writer.writerow([z["code"], z["name"], e["demand_mw"], e["peak_capacity_mw"], e["solar_mw"], e["renewable_ratio"], e["load_factor"], e["data_source"]])

    return buf.getvalue()
