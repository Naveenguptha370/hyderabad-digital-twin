"""Admin SQLite diagnostics REST router (RBAC-protected)."""

from __future__ import annotations

from fastapi import APIRouter, Depends

from app.core.config import get_settings
from app.core.database import engine
from app.core.security import require_roles
from app.services.sqlite_diagnostics import get_sqlite_diagnostics

router = APIRouter(prefix="/admin/db-diagnostics", tags=["Admin"])


@router.get("")
def read_db_diagnostics(_user=Depends(require_roles("admin", "analyst"))):
    settings = get_settings()
    return get_sqlite_diagnostics(engine, settings.sqlite_db_path)
