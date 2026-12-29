"""Smart-city threshold alerts REST router."""

from __future__ import annotations

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.alerts import evaluate_city_alerts
from app.services.snapshot import get_city_snapshot

router = APIRouter(prefix="/alerts", tags=["Alerts"])


@router.get("")
def list_alerts(
    severity: str | None = Query(default=None),
    domain: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    snapshot = get_city_snapshot(db)
    alerts = evaluate_city_alerts(snapshot)
    if severity:
        alerts = [a for a in alerts if a["severity"] == severity.lower()]
    if domain:
        alerts = [a for a in alerts if a["domain"] == domain.lower()]
    return {"data_source": "SIMULATED", "count": len(alerts), "items": alerts}
