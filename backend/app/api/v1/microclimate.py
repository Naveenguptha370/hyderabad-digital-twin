"""Microclimate, lighting, parking, and school-zone safety REST router."""

from __future__ import annotations

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.dispersion import estimate_wind_dispersed_pm25
from app.services.parking import estimate_parking_saturation
from app.services.school_safety import compute_school_safety_score
from app.services.snapshot import get_city_snapshot
from app.services.street_lighting import estimate_lighting_savings

router = APIRouter(prefix="/microclimate", tags=["Microclimate & Streets"])


@router.get("/dispersion")
def dispersion_report(db: Session = Depends(get_db)):
    snap = get_city_snapshot(db)
    return {"data_source": "PREDICTED", "items": [{"code": z["code"], "name": z["name"], **estimate_wind_dispersed_pm25(z["pollution"]["pm25"], z["pollution"]["wind_speed_kmph"], z["flood"]["rainfall_mm_hr"])} for z in snap["zones"]]}


@router.get("/lighting")
def lighting_report(lamps: int = Query(default=1200, ge=100, le=50000), dimming_pct: float = Query(default=35.0, ge=0.0, le=70.0)):
    return estimate_lighting_savings(lamps, dimming_pct)


@router.get("/parking")
def parking_report(occupied: int = Query(default=78, ge=0), total: int = Query(default=100, ge=1)):
    return estimate_parking_saturation(occupied, total)


@router.get("/school-safety")
def school_safety_report(db: Session = Depends(get_db)):
    snap = get_city_snapshot(db)
    return {"data_source": "PREDICTED", "items": [{"code": z["code"], "name": z["name"], **compute_school_safety_score(z["traffic"]["congestion_index"], z["traffic"]["avg_speed_kmph"], z["pollution"]["aqi"])} for z in snap["zones"]]}
