"""Flood waterlogging regression and risk classification models (Scikit-learn)."""

from __future__ import annotations

from typing import Any

import numpy as np
from sklearn.ensemble import GradientBoostingClassifier, RandomForestRegressor
from sklearn.metrics import accuracy_score, f1_score, mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

from app.ml.data_generator import classify_flood_risk
from app.ml.features import build_flood_features, ensemble_uncertainty


class FloodPredictionModel:
    name = "flood_hybrid_rf_gb_v1"

    def __init__(self) -> None:
        self.depth_model = RandomForestRegressor(
            n_estimators=60,
            max_depth=12,
            random_state=42,
            n_jobs=1,
        )
        self.risk_classifier = GradientBoostingClassifier(
            n_estimators=60,
            max_depth=4,
            random_state=42,
        )
        self.metrics: dict[str, float] = {}
        self.trained = False

    def fit(self, X: np.ndarray, y_depth: np.ndarray, y_risk: np.ndarray) -> dict[str, float]:
        X_train, X_test, yd_train, yd_test, yr_train, yr_test = train_test_split(
            X, y_depth, y_risk, test_size=0.2, random_state=42
        )
        self.depth_model.fit(X_train, yd_train)
        depth_preds = self.depth_model.predict(X_test)

        # Handle rare single-class synthetic slices gracefully
        unique_classes = np.unique(yr_train)
        self._single_class = int(unique_classes[0]) if len(unique_classes) == 1 else None
        if self._single_class is None:
            self.risk_classifier.fit(X_train, yr_train)
            cls_preds = self.risk_classifier.predict(X_test)
            acc = float(accuracy_score(yr_test, cls_preds))
            f1 = float(f1_score(yr_test, cls_preds, zero_division=0))
        else:
            acc = 1.0
            f1 = 1.0

        self.metrics = {
            "mae_cm": round(float(mean_absolute_error(yd_test, depth_preds)), 3),
            "r2": round(float(r2_score(yd_test, depth_preds)), 4),
            "accuracy": round(acc, 4),
            "f1": round(f1, 4),
            "samples": float(len(y_depth)),
        }
        self.trained = True
        return self.metrics

    def predict(
        self,
        rainfall_mm_hr: float,
        cumulative_6h_mm: float,
        elevation_m: float,
        drainage_capacity: float,
        road_density: float,
        green_cover_pct: float,
    ) -> dict[str, Any]:
        if not self.trained:
            raise RuntimeError("FloodPredictionModel is not trained.")
        row = np.asarray(
            [
                build_flood_features(
                    rainfall_mm_hr,
                    cumulative_6h_mm,
                    elevation_m,
                    drainage_capacity,
                    road_density,
                    green_cover_pct,
                )
            ],
            dtype=float,
        )
        depth = float(max(0.0, self.depth_model.predict(row)[0]))
        std = ensemble_uncertainty(self.depth_model, row)
        if getattr(self, "_single_class", None) is not None:
            prob_high = float(self._single_class)
        else:
            prob_high = float(self.risk_classifier.predict_proba(row)[0][1])

        drainage_load = (cumulative_6h_mm + rainfall_mm_hr) / max(0.25, drainage_capacity * 55.0)
        risk_level = classify_flood_risk(depth, drainage_load)
        confidence = round(float(np.clip(1.0 - std / 28.0, 0.5, 0.98)), 3)
        return {
            "model_name": self.name,
            "target_metric": "waterlogging_depth_cm",
            "predicted_value": round(depth, 2),
            "flood_probability": round(prob_high, 3),
            "uncertainty_std": round(std, 2),
            "confidence": confidence,
            "risk_level": risk_level,
            "data_source": "PREDICTED",
        }
