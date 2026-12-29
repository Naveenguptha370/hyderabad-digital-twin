"""Air pollution (PM2.5 & AQI) prediction model (Scikit-learn RandomForestRegressor)."""

from __future__ import annotations

from typing import Any

import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

from app.ml.data_generator import compute_aqi
from app.ml.features import build_pollution_features, ensemble_uncertainty


def classify_aqi_risk(aqi: float) -> str:
    if aqi >= 250:
        return "critical"
    if aqi >= 150:
        return "high"
    if aqi >= 90:
        return "moderate"
    return "low"


class PollutionPredictionModel:
    name = "pollution_random_forest_v1"

    def __init__(self) -> None:
        self.model = RandomForestRegressor(
            n_estimators=60,
            max_depth=12,
            random_state=42,
            n_jobs=1,
        )
        self.metrics: dict[str, float] = {}
        self.trained = False

    def fit(self, X: np.ndarray, y_pm25: np.ndarray) -> dict[str, float]:
        X_train, X_test, y_train, y_test = train_test_split(
            X, y_pm25, test_size=0.2, random_state=42
        )
        self.model.fit(X_train, y_train)
        preds = self.model.predict(X_test)
        self.metrics = {
            "mae_pm25": round(float(mean_absolute_error(y_test, preds)), 3),
            "r2": round(float(r2_score(y_test, preds)), 4),
            "samples": float(len(y_pm25)),
        }
        self.trained = True
        return self.metrics

    def predict(
        self,
        hour: int,
        day_of_week: int,
        vehicle_count: float,
        rainfall_mm_hr: float,
        wind_speed_kmph: float,
        temperature_c: float,
        green_cover_pct: float,
        road_density: float,
    ) -> dict[str, Any]:
        if not self.trained:
            raise RuntimeError("PollutionPredictionModel is not trained.")
        row = np.asarray(
            [
                build_pollution_features(
                    hour,
                    day_of_week,
                    vehicle_count,
                    rainfall_mm_hr,
                    wind_speed_kmph,
                    temperature_c,
                    green_cover_pct,
                    road_density,
                )
            ],
            dtype=float,
        )
        pm25 = float(np.clip(self.model.predict(row)[0], 8.0, 280.0))
        std = ensemble_uncertainty(self.model, row)
        pm10 = round(pm25 * 1.72, 1)
        no2 = round(max(6.0, 18.0 + pm25 * 0.42), 1)
        aqi = compute_aqi(pm25, pm10, no2)
        confidence = round(float(np.clip(1.0 - std / 60.0, 0.45, 0.98)), 3)
        return {
            "model_name": self.name,
            "target_metric": "pm25",
            "predicted_value": round(pm25, 2),
            "predicted_pm10": pm10,
            "predicted_aqi": aqi,
            "uncertainty_std": round(std, 2),
            "confidence": confidence,
            "risk_level": classify_aqi_risk(aqi),
            "data_source": "PREDICTED",
        }
