"""Energy demand forecasting model (Scikit-learn RandomForestRegressor)."""

from __future__ import annotations

from typing import Any

import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

from app.ml.features import build_energy_features, ensemble_uncertainty


def classify_energy_risk(load_factor: float) -> str:
    if load_factor >= 0.95:
        return "critical"
    if load_factor >= 0.82:
        return "high"
    if load_factor >= 0.68:
        return "moderate"
    return "low"


class EnergyPredictionModel:
    name = "energy_demand_rf_v1"

    def __init__(self) -> None:
        self.model = RandomForestRegressor(
            n_estimators=60,
            max_depth=12,
            random_state=42,
            n_jobs=1,
        )
        self.metrics: dict[str, float] = {}
        self.trained = False

    def fit(self, X: np.ndarray, y_mw: np.ndarray) -> dict[str, float]:
        X_train, X_test, y_train, y_test = train_test_split(
            X, y_mw, test_size=0.2, random_state=42
        )
        self.model.fit(X_train, y_train)
        preds = self.model.predict(X_test)
        self.metrics = {
            "mae_mw": round(float(mean_absolute_error(y_test, preds)), 3),
            "r2": round(float(r2_score(y_test, preds)), 4),
            "samples": float(len(y_mw)),
        }
        self.trained = True
        return self.metrics

    def predict(
        self,
        hour: int,
        day_of_week: int,
        temperature_c: float,
        rainfall_mm_hr: float,
        population: float,
        base_energy_mw: float,
    ) -> dict[str, Any]:
        if not self.trained:
            raise RuntimeError("EnergyPredictionModel is not trained.")
        row = np.asarray(
            [
                build_energy_features(
                    hour, day_of_week, temperature_c, rainfall_mm_hr, population, base_energy_mw
                )
            ],
            dtype=float,
        )
        demand_mw = float(max(20.0, self.model.predict(row)[0]))
        std = ensemble_uncertainty(self.model, row)
        peak_capacity = base_energy_mw * 1.38
        load_factor = demand_mw / max(1.0, peak_capacity)
        confidence = round(float(np.clip(1.0 - std / max(30.0, demand_mw * 0.4), 0.5, 0.98)), 3)
        return {
            "model_name": self.name,
            "target_metric": "energy_demand_mw",
            "predicted_value": round(demand_mw, 2),
            "load_factor": round(load_factor, 3),
            "uncertainty_std": round(std, 2),
            "confidence": confidence,
            "risk_level": classify_energy_risk(load_factor),
            "data_source": "PREDICTED",
        }
