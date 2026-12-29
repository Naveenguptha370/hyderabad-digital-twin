"""Explainable AI and urban mitigation advisor REST endpoints."""

from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.ml.explainability import (
    ENERGY_FEATURE_NAMES,
    FLOOD_FEATURE_NAMES,
    POLLUTION_FEATURE_NAMES,
    TRAFFIC_FEATURE_NAMES,
    extract_feature_importances,
)
from app.ml.model_registry import get_model_registry
from app.services.energy_advisor import recommend_energy_actions
from app.services.flood_advisor import plan_flood_mitigation
from app.services.snapshot import get_city_snapshot

router = APIRouter(tags=["Explainable AI & Advisors"])


@router.get("/models/explain")
def explain_models():
    reg = get_model_registry()
    if not reg.is_ready:
        reg.load_or_train()
    return {
        "data_source": "SIMULATED_TRAINING_SET",
        "traffic": extract_feature_importances(reg.traffic.model, TRAFFIC_FEATURE_NAMES),
        "flood": extract_feature_importances(reg.flood.depth_model, FLOOD_FEATURE_NAMES),
        "pollution": extract_feature_importances(reg.pollution.model, POLLUTION_FEATURE_NAMES),
        "energy": extract_feature_importances(reg.energy.model, ENERGY_FEATURE_NAMES),
    }


@router.get("/advisors/energy")
def energy_advisor(db: Session = Depends(get_db)):
    snapshot = get_city_snapshot(db)
    recs = recommend_energy_actions(snapshot)
    return {"data_source": "PREDICTED", "count": len(recs), "items": recs}


@router.get("/advisors/flood")
def flood_advisor(db: Session = Depends(get_db)):
    snapshot = get_city_snapshot(db)
    plans = plan_flood_mitigation(snapshot)
    return {"data_source": "PREDICTED", "count": len(plans), "items": plans}
