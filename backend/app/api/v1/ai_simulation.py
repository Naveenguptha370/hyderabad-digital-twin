"""ML prediction, model metrics, and scenario simulation API endpoints."""

from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_client_ip, get_optional_user, require_roles
from app.ml.model_registry import get_model_registry
from app.models.operations import Prediction, SimulationResult, SimulationScenario
from app.models.spatial import CityZone
from app.schemas import PredictionRequest, SimulationRunRequest
from app.services.audit import record_audit_log
from app.services.simulation import run_simulation
from app.services.snapshot import get_city_snapshot

router = APIRouter(tags=["AI & Simulations"])


@router.get("/models/status")
def models_status():
    registry = get_model_registry()
    if not registry.is_ready:
        registry.load_or_train()
    return registry.status()


@router.post("/models/retrain")
def retrain_models(
    request: Request,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "analyst")),
):
    registry = get_model_registry()
    status = registry.train_all(hours=96)
    record_audit_log(
        db,
        user_email=user.email,
        action="models.retrain",
        resource="/api/v1/models/retrain",
        method="POST",
        status_code=200,
        client_ip=get_client_ip(request),
    )
    return status


@router.post("/predictions/forecast")
def predict_zone(payload: PredictionRequest, db: Session = Depends(get_db)):
    zone = db.query(CityZone).filter(CityZone.code == payload.zone_code.upper()).first()
    if zone is None:
        raise HTTPException(status_code=404, detail="City zone not found.")

    registry = get_model_registry()
    if not registry.is_ready:
        registry.load_or_train()

    snapshot = get_city_snapshot(db)
    zone_snap = next((z for z in snapshot["zones"] if z["code"] == zone.code), None)
    if zone_snap is None:
        raise HTTPException(status_code=404, detail="Telemetry snapshot unavailable for zone.")

    target_time = datetime.now(timezone.utc) + timedelta(hours=payload.horizon_hours)
    rain = payload.rainfall_mm_hr if payload.rainfall_mm_hr is not None else zone_snap["flood"]["rainfall_mm_hr"]
    temp = payload.temperature_c if payload.temperature_c is not None else zone_snap["pollution"]["temperature_c"]
    vehicles = zone_snap["traffic"]["vehicle_count"] * payload.vehicle_multiplier

    traffic = registry.traffic.predict(
        target_time.hour, target_time.weekday(), vehicles, rain, zone.road_density, zone.population
    )
    flood = registry.flood.predict(
        rain,
        zone_snap["flood"]["cumulative_6h_mm"] + rain * min(6, payload.horizon_hours) * 0.45,
        zone.elevation_m,
        zone.drainage_capacity,
        zone.road_density,
        zone.green_cover_pct,
    )
    pollution = registry.pollution.predict(
        target_time.hour,
        target_time.weekday(),
        vehicles,
        rain,
        zone_snap["pollution"]["wind_speed_kmph"],
        temp,
        zone.green_cover_pct,
        zone.road_density,
    )
    energy = registry.energy.predict(
        target_time.hour,
        target_time.weekday(),
        temp,
        rain,
        zone.population,
        zone.base_energy_mw,
    )

    for pred in (traffic, flood, pollution, energy):
        db.add(
            Prediction(
                zone_id=zone.id,
                model_name=pred["model_name"],
                target_metric=pred["target_metric"],
                horizon_hours=payload.horizon_hours,
                predicted_value=pred["predicted_value"],
                uncertainty_std=pred["uncertainty_std"],
                confidence=pred["confidence"],
                risk_level=pred["risk_level"],
                data_source="PREDICTED",
                metadata_json=json.dumps({"zone_code": zone.code}),
            )
        )
    db.commit()

    return {
        "zone_code": zone.code,
        "zone_name": zone.name,
        "horizon_hours": payload.horizon_hours,
        "target_timestamp": target_time.isoformat(),
        "data_source": "PREDICTED",
        "traffic": traffic,
        "flood": flood,
        "pollution": pollution,
        "energy": energy,
    }


@router.post("/simulations/run")
def execute_simulation(
    payload: SimulationRunRequest,
    request: Request,
    db: Session = Depends(get_db),
    user=Depends(get_optional_user),
):
    outcome = run_simulation(
        db,
        name=payload.name,
        description=payload.description,
        rainfall_multiplier=payload.rainfall_multiplier,
        vehicle_multiplier=payload.vehicle_multiplier,
        population_multiplier=payload.population_multiplier,
        energy_multiplier=payload.energy_multiplier,
        emission_multiplier=payload.emission_multiplier,
        user_id=user.id if user else None,
        save=payload.save,
    )
    record_audit_log(
        db,
        user_email=user.email if user else "anonymous",
        action="simulation.run",
        resource="/api/v1/simulations/run",
        method="POST",
        status_code=200,
        client_ip=get_client_ip(request),
        details=f"name={payload.name} rain={payload.rainfall_multiplier} veh={payload.vehicle_multiplier}",
    )
    return outcome


@router.get("/simulations/history")
def simulation_history(db: Session = Depends(get_db)):
    scenarios = (
        db.query(SimulationScenario)
        .order_by(desc(SimulationScenario.created_at))
        .limit(20)
        .all()
    )
    items = []
    for s in scenarios:
        res = (
            db.query(SimulationResult)
            .filter(SimulationResult.scenario_id == s.id)
            .order_by(desc(SimulationResult.created_at))
            .first()
        )
        items.append(
            {
                "id": s.id,
                "name": s.name,
                "description": s.description,
                "parameters": {
                    "rainfall_multiplier": s.rainfall_multiplier,
                    "vehicle_multiplier": s.vehicle_multiplier,
                    "population_multiplier": s.population_multiplier,
                    "energy_multiplier": s.energy_multiplier,
                    "emission_multiplier": s.emission_multiplier,
                },
                "overall_risk_score": res.overall_risk_score if res else None,
                "risk_grade": res.risk_grade if res else None,
                "deltas": json.loads(res.deltas_json) if res else {},
                "created_at": s.created_at.isoformat(),
                "data_source": "PREDICTED",
            }
        )
    return {"items": items}
