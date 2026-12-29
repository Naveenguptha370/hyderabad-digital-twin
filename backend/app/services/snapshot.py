"""Telemetry aggregation service for latest zone snapshots from SQLite."""

from __future__ import annotations

from typing import Any

from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.models.spatial import CityZone
from app.models.telemetry import EnergyRecord, PollutionRecord, RainfallRecord, TrafficRecord


def get_city_snapshot(db: Session) -> dict[str, Any]:
    """Return latest telemetry snapshot per Hyderabad zone with explicit provenance tags."""
    zones = db.query(CityZone).order_by(CityZone.name.asc()).all()
    zone_snapshots: list[dict[str, Any]] = []

    for z in zones:
        tr = (
            db.query(TrafficRecord)
            .filter(TrafficRecord.zone_id == z.id)
            .order_by(desc(TrafficRecord.recorded_at))
            .first()
        )
        rf = (
            db.query(RainfallRecord)
            .filter(RainfallRecord.zone_id == z.id)
            .order_by(desc(RainfallRecord.recorded_at))
            .first()
        )
        po = (
            db.query(PollutionRecord)
            .filter(PollutionRecord.zone_id == z.id)
            .order_by(desc(PollutionRecord.recorded_at))
            .first()
        )
        en = (
            db.query(EnergyRecord)
            .filter(EnergyRecord.zone_id == z.id)
            .order_by(desc(EnergyRecord.recorded_at))
            .first()
        )
        zone_snapshots.append(
            {
                "zone_id": z.id,
                "code": z.code,
                "name": z.name,
                "category": z.category,
                "latitude": z.latitude,
                "longitude": z.longitude,
                "grid_x": z.grid_x,
                "grid_z": z.grid_z,
                "population": z.population,
                "elevation_m": z.elevation_m,
                "drainage_capacity": z.drainage_capacity,
                "road_density": z.road_density,
                "green_cover_pct": z.green_cover_pct,
                "building_height_m": z.building_height_m,
                "traffic": {
                    "vehicle_count": tr.vehicle_count if tr else 0,
                    "avg_speed_kmph": tr.avg_speed_kmph if tr else 0.0,
                    "congestion_index": tr.congestion_index if tr else 0.0,
                    "incident_flag": tr.incident_flag if tr else False,
                    "data_source": tr.data_source if tr else "SIMULATED",
                },
                "flood": {
                    "rainfall_mm_hr": rf.rainfall_mm_hr if rf else 0.0,
                    "cumulative_6h_mm": rf.cumulative_6h_mm if rf else 0.0,
                    "drainage_load_ratio": rf.drainage_load_ratio if rf else 0.0,
                    "waterlogging_depth_cm": rf.waterlogging_depth_cm if rf else 0.0,
                    "flood_risk_level": rf.flood_risk_level if rf else "low",
                    "data_source": rf.data_source if rf else "SIMULATED",
                },
                "pollution": {
                    "pm25": po.pm25 if po else 0.0,
                    "pm10": po.pm10 if po else 0.0,
                    "no2": po.no2 if po else 0.0,
                    "aqi": po.aqi if po else 0.0,
                    "wind_speed_kmph": po.wind_speed_kmph if po else 0.0,
                    "temperature_c": po.temperature_c if po else 28.0,
                    "data_source": po.data_source if po else "SIMULATED",
                },
                "energy": {
                    "demand_mw": en.demand_mw if en else 0.0,
                    "peak_capacity_mw": en.peak_capacity_mw if en else z.base_energy_mw * 1.38,
                    "solar_mw": en.solar_mw if en else 0.0,
                    "renewable_ratio": en.renewable_ratio if en else 0.0,
                    "load_factor": en.load_factor if en else 0.0,
                    "data_source": en.data_source if en else "SIMULATED",
                },
            }
        )

    n = max(1, len(zone_snapshots))
    return {
        "city": "Hyderabad",
        "data_source": "SIMULATED",
        "zone_count": len(zone_snapshots),
        "summary": {
            "avg_congestion": round(sum(z["traffic"]["congestion_index"] for z in zone_snapshots) / n, 1),
            "avg_rainfall_mm_hr": round(sum(z["flood"]["rainfall_mm_hr"] for z in zone_snapshots) / n, 2),
            "avg_waterlogging_cm": round(sum(z["flood"]["waterlogging_depth_cm"] for z in zone_snapshots) / n, 2),
            "avg_aqi": round(sum(z["pollution"]["aqi"] for z in zone_snapshots) / n, 1),
            "avg_pm25": round(sum(z["pollution"]["pm25"] for z in zone_snapshots) / n, 1),
            "total_energy_mw": round(sum(z["energy"]["demand_mw"] for z in zone_snapshots), 1),
            "total_solar_mw": round(sum(z["energy"]["solar_mw"] for z in zone_snapshots), 1),
            "high_flood_zones": sum(1 for z in zone_snapshots if z["flood"]["flood_risk_level"] in {"high", "critical"}),
        },
        "zones": zone_snapshots,
    }
