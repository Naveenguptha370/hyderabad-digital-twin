"""City zones, locations, and unified digital twin snapshot endpoints."""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import require_roles
from app.models.spatial import CityZone, Location
from app.schemas import LocationCreateRequest, LocationResponse, ZoneResponse
from app.services.snapshot import get_city_snapshot

router = APIRouter(tags=["City & Spatial"])


@router.get("/snapshot")
def city_snapshot(db: Session = Depends(get_db)):
    return get_city_snapshot(db)


@router.get("/zones", response_model=list[ZoneResponse])
def list_zones(db: Session = Depends(get_db)):
    return db.query(CityZone).order_by(CityZone.name.asc()).all()


@router.get("/zones/{zone_code}", response_model=ZoneResponse)
def get_zone(zone_code: str, db: Session = Depends(get_db)):
    zone = db.query(CityZone).filter(CityZone.code == zone_code.upper()).first()
    if zone is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="City zone not found.")
    return zone


@router.get("/locations", response_model=list[LocationResponse])
def list_locations(
    location_type: str | None = Query(default=None),
    zone_id: int | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(Location)
    if location_type:
        query = query.filter(Location.location_type == location_type)
    if zone_id is not None:
        query = query.filter(Location.zone_id == zone_id)
    return query.order_by(Location.name.asc()).all()


@router.post("/locations", response_model=LocationResponse, status_code=status.HTTP_201_CREATED)
def create_location(
    payload: LocationCreateRequest,
    db: Session = Depends(get_db),
    _user=Depends(require_roles("admin", "analyst")),
):
    zone = db.query(CityZone).filter(CityZone.id == payload.zone_id).first()
    if zone is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="City zone not found.")
    loc = Location(**payload.model_dump())
    db.add(loc)
    db.commit()
    db.refresh(loc)
    return loc
