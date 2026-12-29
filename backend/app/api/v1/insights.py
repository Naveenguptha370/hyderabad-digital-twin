"""Urban insights REST router exposing advisories, corridor stats, presets, and SLA coverage."""

from __future__ import annotations

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.aqi_advisor import classify_aqi_advisory
from app.services.emergency_coverage import analyze_emergency_coverage
from app.services.scenario_presets import list_scenario_presets
from app.services.snapshot import get_city_snapshot
from app.services.traffic_stats import summarize_corridor_stats

router = APIRouter(prefix="/insights", tags=["Insights"])


@router.get("/aqi-advisory")
def get_aqi_advisory(aqi: float = Query(..., ge=0.0, le=500.0)):
    return {"aqi": aqi, **classify_aqi_advisory(aqi)}


@router.get("/traffic-stats")
def get_traffic_stats(db: Session = Depends(get_db)):
    snapshot = get_city_snapshot(db)
    return summarize_corridor_stats(snapshot["zones"])


@router.get("/presets")
def get_presets():
    return {"items": list_scenario_presets()}


@router.get("/emergency-coverage")
def get_emergency_coverage(
    sla_minutes: float = Query(default=15.0, ge=5.0, le=60.0),
    db: Session = Depends(get_db),
):
    snapshot = get_city_snapshot(db)
    codes = [z["code"] for z in snapshot["zones"]]
    return analyze_emergency_coverage(["SECN", "HITEC", "BANJ"], codes, sla_minutes=sla_minutes)
