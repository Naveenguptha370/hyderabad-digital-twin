"""Health and system provenance endpoints."""

from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.migrations import get_current_version
from app.ml.model_registry import get_model_registry
from app.services.websocket_manager import broadcaster

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("")
def health_check(db: Session = Depends(get_db)):
    settings = get_settings()
    db.execute(text("SELECT 1")).scalar()
    version = get_current_version(db.get_bind())
    registry = get_model_registry()
    return {
        "status": "ok",
        "app": settings.app_name,
        "version": settings.app_version,
        "database": "sqlite",
        "schema_version": version,
        "ml_ready": registry.is_ready,
        "ws_clients": broadcaster.active_count,
        "data_transparency": "Simulated baseline telemetry labeled SIMULATED; ML forecasts labeled PREDICTED.",
    }
