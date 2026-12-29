"""Urban planning and sustainability REST router."""

from __future__ import annotations

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.drainage_roi import estimate_drainage_upgrade
from app.services.ev_charging import estimate_ev_station_needs
from app.services.green_cover_advisor import recommend_green_corridors
from app.services.heat_island import compute_uhi_index
from app.services.snapshot import get_city_snapshot
from app.services.transit_shift import simulate_transit_shift

router = APIRouter(prefix="/planning", tags=["Urban Planning"])


@router.get("/uhi")
def get_uhi_report(db: Session = Depends(get_db)):
    snapshot = get_city_snapshot(db)
    items = [
        {
            "code": z["code"],
            "name": z["name"],
            **compute_uhi_index(z["pollution"]["temperature_c"], z["green_cover_pct"], z["road_density"]),
        }
        for z in snapshot["zones"]
    ]
    items.sort(key=lambda item: item["uhi_score"], reverse=True)
    return {"data_source": "PREDICTED", "items": items}


@router.get("/green-corridors")
def get_green_corridors(
    target_pct: float = Query(default=25.0, ge=5.0, le=60.0),
    db: Session = Depends(get_db),
):
    snapshot = get_city_snapshot(db)
    items = recommend_green_corridors(snapshot["zones"], target_green_pct=target_pct)
    return {"data_source": "PREDICTED", "items": items}


@router.get("/ev-charging")
def get_ev_plan(
    ev_share: float = Query(default=0.25, ge=0.0, le=1.0),
    db: Session = Depends(get_db),
):
    snapshot = get_city_snapshot(db)
    items = []
    for z in snapshot["zones"]:
        headroom = max(0.0, z["energy"]["peak_capacity_mw"] - z["energy"]["demand_mw"])
        items.append({
            "code": z["code"],
            "name": z["name"],
            **estimate_ev_station_needs(z["traffic"]["vehicle_count"], ev_share, headroom),
        })
    return {"data_source": "PREDICTED", "items": items}


@router.get("/transit-shift")
def get_transit_shift(
    shift_pct: float = Query(default=20.0, ge=0.0, le=50.0),
    db: Session = Depends(get_db),
):
    snapshot = get_city_snapshot(db)
    items = [
        {
            "code": z["code"],
            "name": z["name"],
            **simulate_transit_shift(z["traffic"]["congestion_index"], z["pollution"]["pm25"], shift_pct),
        }
        for z in snapshot["zones"]
    ]
    return {"data_source": "PREDICTED", "items": items}


@router.get("/drainage-roi")
def get_drainage_roi(
    upgrade_pct: float = Query(default=35.0, ge=0.0, le=100.0),
    db: Session = Depends(get_db),
):
    snapshot = get_city_snapshot(db)
    items = [
        {
            "code": z["code"],
            "name": z["name"],
            **estimate_drainage_upgrade(z["flood"]["waterlogging_depth_cm"], z["drainage_capacity"], upgrade_pct),
        }
        for z in snapshot["zones"]
    ]
    return {"data_source": "PREDICTED", "items": items}
