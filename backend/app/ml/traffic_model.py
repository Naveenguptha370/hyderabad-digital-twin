"""Traffic congestion prediction model (Scikit-learn RandomForestRegressor)."""

from __future__ import annotations

from typing import Any

import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

from app.ml.data_generator import classify_congestion_risk
from app.ml.features import build_traffic_features, ensemble_uncertainty


class TrafficPredictionModel:
    name = "traffic_random_forest_v1"

    def __init__(self) -> None:
        self.model = RandomForestRegressor(
            n_estimators=60,
            max_depth=12,
            random_state=42,
            n_jobs=1,
        )
        self.metrics: dict[str, float] = {}
        self.trained = False

    def fit(self, X: np.ndarray, y: np.ndarray) -> dict[str, float]:
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        self.model.fit(X_train, y_train)
        preds = self.model.predict(X_test)
        self.metrics = {
            "mae": round(float(mean_absolute_error(y_test, preds)), 3),
            "r2": round(float(r2_score(y_test, preds)), 4),
            "samples": float(len(y)),
        }
        self.trained = True
        return self.metrics

    def predict(
        self,
        hour: int,
        day_of_week: int,
        vehicle_count: float,
        rainfall_mm_hr: float,
        road_density: float,
        population: float,
    ) -> dict[str, Any]:
        if not self.trained:
            raise RuntimeError("TrafficPredictionModel is not trained.")
        row = np.asarray(
            [
                build_traffic_features(
                    hour, day_of_week, vehicle_count, rainfall_mm_hr, road_density, population
                )
            ],
            dtype=float,
        )
        value = float(np.clip(self.model.predict(row)[0], 5.0, 99.0))
        std = ensemble_uncertainty(self.model, row)
        confidence = round(float(np.clip(1.0 - std / 45.0, 0.45, 0.98)), 3)
        return {
            "model_name": self.name,
            "target_metric": "congestion_index",
            "predicted_value": round(value, 2),
            "uncertainty_std": round(std, 2),
            "confidence": confidence,
            "risk_level": classify_congestion_risk(value),
            "data_source": "PREDICTED",
        }
