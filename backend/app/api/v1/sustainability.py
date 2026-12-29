"""Sustainability analytics REST router."""

from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.carbon_intensity import compute_grid_carbon_intensity
from app.services.noise_model import estimate_traffic_noise_dba
from app.services.resilience import compute_resilience_score
from app.services.snapshot import get_city_snapshot
from app.services.walkability import compute_walkability_index
from app.services.waste_estimator import estimate_daily_waste
from app.services.water_demand import estimate_water_demand_mld

router = APIRouter(prefix="/sustainability", tags=["Sustainability"])


@router.get("/water")
def water_report(db: Session = Depends(get_db)):
    snap = get_city_snapshot(db)
    return {"data_source": "SIMULATED", "items": [{"code": z["code"], "name": z["name"], **estimate_water_demand_mld(z["population"], z["pollution"]["temperature_c"])} for z in snap["zones"]]}


@router.get("/waste")
def waste_report(db: Session = Depends(get_db)):
    snap = get_city_snapshot(db)
    return {"data_source": "SIMULATED", "items": [{"code": z["code"], "name": z["name"], **estimate_daily_waste(z["population"])} for z in snap["zones"]]}


@router.get("/noise")
def noise_report(db: Session = Depends(get_db)):
    snap = get_city_snapshot(db)
    return {"data_source": "PREDICTED", "items": [{"code": z["code"], "name": z["name"], **estimate_traffic_noise_dba(z["traffic"]["vehicle_count"], z["traffic"]["avg_speed_kmph"])} for z in snap["zones"]]}


@router.get("/walkability")
def walkability_report(db: Session = Depends(get_db)):
    snap = get_city_snapshot(db)
    return {"data_source": "PREDICTED", "items": [{"code": z["code"], "name": z["name"], **compute_walkability_index(z["green_cover_pct"], z["traffic"]["congestion_index"], z["pollution"]["aqi"])} for z in snap["zones"]]}


@router.get("/carbon")
def carbon_report(db: Session = Depends(get_db)):
    snap = get_city_snapshot(db)
    return {"data_source": "PREDICTED", "items": [{"code": z["code"], "name": z["name"], **compute_grid_carbon_intensity(z["energy"]["renewable_ratio"])} for z in snap["zones"]]}


@router.get("/resilience")
def resilience_report(db: Session = Depends(get_db)):
    snap = get_city_snapshot(db)
    return {"data_source": "PREDICTED", "items": [{"code": z["code"], "name": z["name"], **compute_resilience_score(z["elevation_m"], z["drainage_capacity"], z["green_cover_pct"], z["energy"]["renewable_ratio"])} for z in snap["zones"]]}
