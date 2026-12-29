"""CSV telemetry export REST router."""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import PlainTextResponse
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.exports import snapshot_to_csv
from app.services.snapshot import get_city_snapshot

router = APIRouter(prefix="/exports", tags=["Exports"])


@router.get("/{domain}.csv", response_class=PlainTextResponse)
def export_domain_csv(domain: str, db: Session = Depends(get_db)):
    snapshot = get_city_snapshot(db)
    try:
        csv_body = snapshot_to_csv(snapshot, domain)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return PlainTextResponse(
        content=csv_body,
        media_type="text/csv",
        headers={"Content-Disposition": f'attachment; filename="hyderabad_{domain.lower()}.csv"'},
    )
