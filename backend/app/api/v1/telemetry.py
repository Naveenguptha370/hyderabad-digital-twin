"""Domain telemetry endpoints for traffic, flood, pollution, and energy modules."""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.spatial import CityZone
from app.models.telemetry import EnergyRecord, PollutionRecord, RainfallRecord, TrafficRecord
from app.services.routing import compute_shortest_route
from app.services.snapshot import get_city_snapshot

router = APIRouter(tags=["Domain Telemetry"])


def _zone_id_by_code(db: Session, zone_code: str | None) -> int | None:
    if not zone_code:
        return None
    z = db.query(CityZone).filter(CityZone.code == zone_code.upper()).first()
    if z is None:
        raise HTTPException(status_code=404, detail=f"Zone '{zone_code}' not found.")
    return z.id


@router.get("/traffic")
def get_traffic_overview(
    zone_code: str | None = Query(default=None),
    limit: int = Query(default=24, ge=1, le=200),
    db: Session = Depends(get_db),
):
    snapshot = get_city_snapshot(db)
    hotspots = sorted(
        snapshot["zones"], key=lambda z: z["traffic"]["congestion_index"], reverse=True
    )
    qid = _zone_id_by_code(db, zone_code)
    q = db.query(TrafficRecord)
    if qid is not None:
        q = q.filter(TrafficRecord.zone_id == qid)
    rows = q.order_by(desc(TrafficRecord.recorded_at)).limit(limit).all()
    return {
        "data_source": "SIMULATED",
        "hotspots": [
            {
                "code": z["code"],
                "name": z["name"],
                **z["traffic"],
            }
            for z in hotspots
        ],
        "history": [
            {
                "zone_id": r.zone_id,
                "recorded_at": r.recorded_at.isoformat(),
                "vehicle_count": r.vehicle_count,
                "avg_speed_kmph": r.avg_speed_kmph,
                "congestion_index": r.congestion_index,
                "incident_flag": r.incident_flag,
                "data_source": r.data_source,
            }
            for r in reversed(rows)
        ],
        "alternative_route_example": compute_shortest_route(
            "GACH",
            "SECN",
            blocked_zones=["BEGM"] if hotspots and hotspots[0]["code"] == "BEGM" else [],
            congestion_map={z["code"]: z["traffic"]["congestion_index"] for z in hotspots},
        ),
    }


@router.get("/flood")
def get_flood_overview(
    zone_code: str | None = Query(default=None),
    limit: int = Query(default=24, ge=1, le=200),
    db: Session = Depends(get_db),
):
    snapshot = get_city_snapshot(db)
    risk_zones = sorted(
        snapshot["zones"], key=lambda z: z["flood"]["waterlogging_depth_cm"], reverse=True
    )
    qid = _zone_id_by_code(db, zone_code)
    q = db.query(RainfallRecord)
    if qid is not None:
        q = q.filter(RainfallRecord.zone_id == qid)
    rows = q.order_by(desc(RainfallRecord.recorded_at)).limit(limit).all()
    return {
        "data_source": "SIMULATED",
        "risk_zones": [
            {
                "code": z["code"],
                "name": z["name"],
                "elevation_m": z["elevation_m"],
                "drainage_capacity": z["drainage_capacity"],
                **z["flood"],
            }
            for z in risk_zones
        ],
        "history": [
            {
                "zone_id": r.zone_id,
                "recorded_at": r.recorded_at.isoformat(),
                "rainfall_mm_hr": r.rainfall_mm_hr,
                "cumulative_6h_mm": r.cumulative_6h_mm,
                "drainage_load_ratio": r.drainage_load_ratio,
                "waterlogging_depth_cm": r.waterlogging_depth_cm,
                "flood_risk_level": r.flood_risk_level,
                "data_source": r.data_source,
            }
            for r in reversed(rows)
        ],
    }


@router.get("/pollution")
def get_pollution_overview(
    zone_code: str | None = Query(default=None),
    limit: int = Query(default=24, ge=1, le=200),
    db: Session = Depends(get_db),
):
    snapshot = get_city_snapshot(db)
    hotspots = sorted(snapshot["zones"], key=lambda z: z["pollution"]["aqi"], reverse=True)
    qid = _zone_id_by_code(db, zone_code)
    q = db.query(PollutionRecord)
    if qid is not None:
        q = q.filter(PollutionRecord.zone_id == qid)
    rows = q.order_by(desc(PollutionRecord.recorded_at)).limit(limit).all()
    return {
        "data_source": "SIMULATED",
        "hotspots": [
            {
                "code": z["code"],
                "name": z["name"],
                "green_cover_pct": z["green_cover_pct"],
                **z["pollution"],
            }
            for z in hotspots
        ],
        "history": [
            {
                "zone_id": r.zone_id,
                "recorded_at": r.recorded_at.isoformat(),
                "pm25": r.pm25,
                "pm10": r.pm10,
                "no2": r.no2,
                "aqi": r.aqi,
                "wind_speed_kmph": r.wind_speed_kmph,
                "temperature_c": r.temperature_c,
                "data_source": r.data_source,
            }
            for r in reversed(rows)
        ],
    }


@router.get("/energy")
def get_energy_overview(
    zone_code: str | None = Query(default=None),
    limit: int = Query(default=24, ge=1, le=200),
    db: Session = Depends(get_db),
):
    snapshot = get_city_snapshot(db)
    consumers = sorted(snapshot["zones"], key=lambda z: z["energy"]["demand_mw"], reverse=True)
    qid = _zone_id_by_code(db, zone_code)
    q = db.query(EnergyRecord)
    if qid is not None:
        q = q.filter(EnergyRecord.zone_id == qid)
    rows = q.order_by(desc(EnergyRecord.recorded_at)).limit(limit).all()
    return {
        "data_source": "SIMULATED",
        "total_demand_mw": snapshot["summary"]["total_energy_mw"],
        "total_solar_mw": snapshot["summary"]["total_solar_mw"],
        "zones": [
            {
                "code": z["code"],
                "name": z["name"],
                **z["energy"],
            }
            for z in consumers
        ],
        "history": [
            {
                "zone_id": r.zone_id,
                "recorded_at": r.recorded_at.isoformat(),
                "demand_mw": r.demand_mw,
                "peak_capacity_mw": r.peak_capacity_mw,
                "solar_mw": r.solar_mw,
                "renewable_ratio": r.renewable_ratio,
                "load_factor": r.load_factor,
                "data_source": r.data_source,
            }
            for r in reversed(rows)
        ],
    }
