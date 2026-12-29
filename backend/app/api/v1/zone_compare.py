"""Multi-zone side-by-side comparison REST router."""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.snapshot import get_city_snapshot
from app.services.zone_compare import compare_zones

router = APIRouter(prefix="/zones-compare", tags=["Zones"])


@router.get("")
def compare_city_zones(
    codes: str = Query(..., description="Comma-separated zone codes, e.g. HITEC,CHAR"),
    db: Session = Depends(get_db),
):
    snapshot = get_city_snapshot(db)
    try:
        return compare_zones(snapshot, codes.split(","))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
