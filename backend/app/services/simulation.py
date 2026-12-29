"""Multi-variable smart-city scenario simulation engine backed by ML models."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any

from sqlalchemy.orm import Session

from app.ml.model_registry import get_model_registry
from app.models.operations import SimulationResult, SimulationScenario
from app.services.snapshot import get_city_snapshot


def _risk_grade(score: float) -> str:
    if score >= 75:
        return "critical"
    if score >= 55:
        return "high"
    if score >= 35:
        return "moderate"
    return "low"


def _pct_delta(base: float, new: float) -> float:
    if abs(base) < 1e-6:
        return 0.0
    return round(((new - base) / base) * 100.0, 2)


def run_simulation(
    db: Session,
    *,
    name: str,
    description: str = "",
    rainfall_multiplier: float = 1.0,
    vehicle_multiplier: float = 1.0,
    population_multiplier: float = 1.0,
    energy_multiplier: float = 1.0,
    emission_multiplier: float = 1.0,
    user_id: int | None = None,
    save: bool = True,
) -> dict[str, Any]:
    """Compare current baseline against ML-predicted modified urban scenario."""
    snapshot = get_city_snapshot(db)
    registry = get_model_registry()
    if not registry.is_ready:
        registry.load_or_train()

    now = datetime.now(timezone.utc)
    zone_impacts: list[dict[str, Any]] = []

    base_cong_list, pred_cong_list = [], []
    base_flood_list, pred_flood_list = [], []
    base_aqi_list, pred_aqi_list = [], []
    base_energy_list, pred_energy_list = [], []

    for z in snapshot["zones"]:
        base_rain = z["flood"]["rainfall_mm_hr"]
        mod_rain = max(0.0, base_rain * rainfall_multiplier)
        mod_cum_6h = max(0.0, z["flood"]["cumulative_6h_mm"] * rainfall_multiplier)
        mod_vehicles = max(120.0, z["traffic"]["vehicle_count"] * vehicle_multiplier * (0.7 + 0.3 * population_multiplier))
        mod_temp = z["pollution"]["temperature_c"]

        tr_pred = registry.traffic.predict(
            hour=now.hour,
            day_of_week=now.weekday(),
            vehicle_count=mod_vehicles,
            rainfall_mm_hr=mod_rain,
            road_density=z["road_density"],
            population=z["population"] * population_multiplier,
        )
        fl_pred = registry.flood.predict(
            rainfall_mm_hr=mod_rain,
            cumulative_6h_mm=mod_cum_6h,
            elevation_m=z["elevation_m"],
            drainage_capacity=z["drainage_capacity"],
            road_density=z["road_density"],
            green_cover_pct=z["green_cover_pct"],
        )
        po_pred = registry.pollution.predict(
            hour=now.hour,
            day_of_week=now.weekday(),
            vehicle_count=mod_vehicles * emission_multiplier,
            rainfall_mm_hr=mod_rain,
            wind_speed_kmph=z["pollution"]["wind_speed_kmph"],
            temperature_c=mod_temp,
            green_cover_pct=z["green_cover_pct"],
            road_density=z["road_density"],
        )
        en_pred = registry.energy.predict(
            hour=now.hour,
            day_of_week=now.weekday(),
            temperature_c=mod_temp,
            rainfall_mm_hr=mod_rain,
            population=z["population"] * population_multiplier,
            base_energy_mw=(z["energy"]["peak_capacity_mw"] / 1.38) * energy_multiplier,
        )

        # Blend slight directional scaling for extreme out-of-distribution multipliers
        pred_cong = min(99.5, tr_pred["predicted_value"] * max(0.7, min(1.25, vehicle_multiplier ** 0.25)))
        pred_depth = max(0.0, fl_pred["predicted_value"] * max(0.5, rainfall_multiplier ** 0.4))
        pred_aqi = min(500.0, max(15.0, po_pred["predicted_aqi"] * max(0.65, emission_multiplier ** 0.35)))
        pred_mw = max(20.0, en_pred["predicted_value"] * max(0.6, energy_multiplier ** 0.3))

        zone_risk = round(
            min(
                100.0,
                pred_cong * 0.28
                + min(100.0, pred_depth * 2.1) * 0.30
                + min(100.0, pred_aqi / 3.0) * 0.24
                + min(100.0, en_pred["load_factor"] * 90.0) * 0.18,
            ),
            1,
        )

        base_cong_list.append(z["traffic"]["congestion_index"])
        pred_cong_list.append(pred_cong)
        base_flood_list.append(z["flood"]["waterlogging_depth_cm"])
        pred_flood_list.append(pred_depth)
        base_aqi_list.append(z["pollution"]["aqi"])
        pred_aqi_list.append(pred_aqi)
        base_energy_list.append(z["energy"]["demand_mw"])
        pred_energy_list.append(pred_mw)

        zone_impacts.append(
            {
                "code": z["code"],
                "name": z["name"],
                "baseline_congestion": round(z["traffic"]["congestion_index"], 1),
                "predicted_congestion": round(pred_cong, 1),
                "baseline_waterlogging_cm": round(z["flood"]["waterlogging_depth_cm"], 2),
                "predicted_waterlogging_cm": round(pred_depth, 2),
                "baseline_aqi": round(z["pollution"]["aqi"], 1),
                "predicted_aqi": round(pred_aqi, 1),
                "baseline_energy_mw": round(z["energy"]["demand_mw"], 1),
                "predicted_energy_mw": round(pred_mw, 1),
                "risk_score": zone_risk,
                "risk_grade": _risk_grade(zone_risk),
            }
        )

    n = max(1, len(zone_impacts))
    baseline = {
        "avg_congestion": round(sum(base_cong_list) / n, 1),
        "avg_waterlogging_cm": round(sum(base_flood_list) / n, 2),
        "avg_aqi": round(sum(base_aqi_list) / n, 1),
        "total_energy_mw": round(sum(base_energy_list), 1),
    }
    predicted = {
        "avg_congestion": round(sum(pred_cong_list) / n, 1),
        "avg_waterlogging_cm": round(sum(pred_flood_list) / n, 2),
        "avg_aqi": round(sum(pred_aqi_list) / n, 1),
        "total_energy_mw": round(sum(pred_energy_list), 1),
    }
    deltas = {
        "congestion_pct": _pct_delta(baseline["avg_congestion"], predicted["avg_congestion"]),
        "waterlogging_pct": _pct_delta(baseline["avg_waterlogging_cm"], predicted["avg_waterlogging_cm"]),
        "aqi_pct": _pct_delta(baseline["avg_aqi"], predicted["avg_aqi"]),
        "energy_pct": _pct_delta(baseline["total_energy_mw"], predicted["total_energy_mw"]),
    }
    overall_risk = round(sum(item["risk_score"] for item in zone_impacts) / n, 1)
    risk_grade = _risk_grade(overall_risk)

    scenario_id = None
    result_id = None
    if save:
        scenario = SimulationScenario(
            name=name,
            description=description,
            created_by=user_id,
            rainfall_multiplier=rainfall_multiplier,
            vehicle_multiplier=vehicle_multiplier,
            population_multiplier=population_multiplier,
            energy_multiplier=energy_multiplier,
            emission_multiplier=emission_multiplier,
        )
        db.add(scenario)
        db.flush()
        result = SimulationResult(
            scenario_id=scenario.id,
            baseline_json=json.dumps(baseline),
            predicted_json=json.dumps(predicted),
            deltas_json=json.dumps(deltas),
            zone_impacts_json=json.dumps(zone_impacts),
            overall_risk_score=overall_risk,
            risk_grade=risk_grade,
            data_source="PREDICTED",
        )
        db.add(result)
        db.commit()
        scenario_id = scenario.id
        result_id = result.id

    return {
        "scenario_id": scenario_id,
        "result_id": result_id,
        "name": name,
        "parameters": {
            "rainfall_multiplier": rainfall_multiplier,
            "vehicle_multiplier": vehicle_multiplier,
            "population_multiplier": population_multiplier,
            "energy_multiplier": energy_multiplier,
            "emission_multiplier": emission_multiplier,
        },
        "baseline": baseline,
        "predicted": predicted,
        "deltas": deltas,
        "overall_risk_score": overall_risk,
        "risk_grade": risk_grade,
        "zone_impacts": sorted(zone_impacts, key=lambda item: item["risk_score"], reverse=True),
        "data_source": "PREDICTED",
        "provenance_note": "Baseline uses SIMULATED Hyderabad telemetry; modified outcomes are PREDICTED by Scikit-learn models.",
    }
