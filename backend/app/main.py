"""FastAPI application entrypoint for Hyderabad Digital Twin (SQLite ONLY)."""

from __future__ import annotations

import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, WebSocket, WebSocketDisconnect, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.v1 import (
    advisors,
    ai_simulation,
    alerts,
    assistant,
    auth,
    city,
    db_diagnostics,
    emergency,
    exports,
    health,
    insights,
    planning,
    sustainability,
    telemetry,
    zone_compare,
)
from app.core.config import get_settings
from app.core.database import SessionLocal, engine
from app.core.migrations import run_migrations
from app.core.security import get_client_ip, rate_limiter
from app.ml.model_registry import get_model_registry
from app.services.seeder import seed_database
from app.services.snapshot import get_city_snapshot
from app.services.websocket_manager import broadcaster


@asynccontextmanager
async def lifespan(_app: FastAPI):
    settings = get_settings()
    run_migrations(engine)
    if settings.seed_default_data:
        db = SessionLocal()
        try:
            seed_database(db, hours=48)
        finally:
            db.close()
    get_model_registry().load_or_train()
    yield


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="AI-Powered Smart City Digital Twin Simulator for Hyderabad (SQLite ONLY).",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.middleware("http")
    async def rate_limit_middleware(request: Request, call_next):
        if request.url.path.startswith("/api/"):
            client_ip = get_client_ip(request)
            if not rate_limiter.allow(client_ip):
                return JSONResponse(
                    status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                    content={"detail": "Rate limit exceeded. Please retry shortly."},
                )
        return await call_next(request)

    @app.exception_handler(ValueError)
    async def value_error_handler(_request: Request, exc: ValueError):
        return JSONResponse(status_code=400, content={"detail": str(exc)})

    for module in (
        health,
        auth,
        city,
        telemetry,
        emergency,
        ai_simulation,
        assistant,
        alerts,
        exports,
        zone_compare,
        db_diagnostics,
        advisors,
        insights,
        planning,
        sustainability,
    ):
        app.include_router(module.router, prefix="/api/v1")

    @app.get("/")
    def root():
        return {
            "app": settings.app_name,
            "version": settings.app_version,
            "docs": "/docs",
            "database": "SQLite ONLY",
        }

    @app.websocket("/ws/telemetry")
    async def telemetry_ws(websocket: WebSocket):
        await broadcaster.connect(websocket)
        try:
            while True:
                db = SessionLocal()
                try:
                    snapshot = get_city_snapshot(db)
                finally:
                    db.close()
                await websocket.send_json({"type": "snapshot", "payload": snapshot})
                await asyncio.sleep(5.0)
        except WebSocketDisconnect:
            broadcaster.disconnect(websocket)
        except Exception:
            broadcaster.disconnect(websocket)

    return app


app = create_app()
