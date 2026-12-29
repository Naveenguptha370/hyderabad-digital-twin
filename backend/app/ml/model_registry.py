"""Model registry for training, persisting, loading, and monitoring ML models."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import joblib
import numpy as np

from app.core.config import get_settings
from app.ml.data_generator import HYDERABAD_ZONES, generate_zone_timeseries
from app.ml.energy_model import EnergyPredictionModel
from app.ml.features import (
    build_energy_features,
    build_flood_features,
    build_pollution_features,
    build_traffic_features,
)
from app.ml.flood_model import FloodPredictionModel
from app.ml.pollution_model import PollutionPredictionModel
from app.ml.traffic_model import TrafficPredictionModel


class ModelRegistry:
    """In-process registry persisting Scikit-learn pipelines to disk with joblib."""

    def __init__(self, artifacts_dir: str | Path | None = None) -> None:
        self.artifacts_dir = Path(artifacts_dir or get_settings().ml_artifacts_dir)
        self.artifacts_dir.mkdir(parents=True, exist_ok=True)
        self.artifact_path = self.artifacts_dir / "hyderabad_models.joblib"
        self.traffic = TrafficPredictionModel()
        self.flood = FloodPredictionModel()
        self.pollution = PollutionPredictionModel()
        self.energy = EnergyPredictionModel()
        self.trained_at: str | None = None
        self.is_ready = False

    def train_all(self, hours: int = 96, seed: int = 42) -> dict[str, Any]:
        """Train all four ML models from deterministic synthetic Hyderabad data."""
        tx, ty = [], []
        fx, fy_depth, fy_risk = [], [], []
        px, py = [], []
        ex, ey = [], []

        for zone in HYDERABAD_ZONES:
            series = generate_zone_timeseries(zone, hours=hours, seed=seed)
            for tr, rf, po, en in zip(
                series["traffic"],
                series["rainfall"],
                series["pollution"],
                series["energy"],
            ):
                ts = tr["recorded_at"]
                tx.append(
                    build_traffic_features(
                        ts.hour,
                        ts.weekday(),
                        tr["vehicle_count"],
                        rf["rainfall_mm_hr"],
                        zone["road_density"],
                        zone["population"],
                    )
                )
                ty.append(tr["congestion_index"])

                fx.append(
                    build_flood_features(
                        rf["rainfall_mm_hr"],
                        rf["cumulative_6h_mm"],
                        zone["elevation_m"],
                        zone["drainage_capacity"],
                        zone["road_density"],
                        zone["green_cover_pct"],
                    )
                )
                fy_depth.append(rf["waterlogging_depth_cm"])
                fy_risk.append(1 if rf["flood_risk_level"] in {"high", "critical"} else 0)

                px.append(
                    build_pollution_features(
                        ts.hour,
                        ts.weekday(),
                        tr["vehicle_count"],
                        rf["rainfall_mm_hr"],
                        po["wind_speed_kmph"],
                        po["temperature_c"],
                        zone["green_cover_pct"],
                        zone["road_density"],
                    )
                )
                py.append(po["pm25"])

                ex.append(
                    build_energy_features(
                        ts.hour,
                        ts.weekday(),
                        po["temperature_c"],
                        rf["rainfall_mm_hr"],
                        zone["population"],
                        zone["base_energy_mw"],
                    )
                )
                ey.append(en["demand_mw"])

        metrics = {
            "traffic": self.traffic.fit(np.asarray(tx), np.asarray(ty)),
            "flood": self.flood.fit(np.asarray(fx), np.asarray(fy_depth), np.asarray(fy_risk)),
            "pollution": self.pollution.fit(np.asarray(px), np.asarray(py)),
            "energy": self.energy.fit(np.asarray(ex), np.asarray(ey)),
        }
        self.trained_at = datetime.now(timezone.utc).isoformat()
        self.is_ready = True
        self.save()
        return self.status()

    def save(self) -> None:
        self.artifacts_dir.mkdir(parents=True, exist_ok=True)
        joblib.dump(
            {
                "traffic": self.traffic,
                "flood": self.flood,
                "pollution": self.pollution,
                "energy": self.energy,
                "trained_at": self.trained_at,
            },
            self.artifact_path,
        )

    def load_or_train(self) -> dict[str, Any]:
        if self.artifact_path.exists():
            payload = joblib.load(self.artifact_path)
            self.traffic = payload["traffic"]
            self.flood = payload["flood"]
            self.pollution = payload["pollution"]
            self.energy = payload["energy"]
            self.trained_at = payload.get("trained_at")
            self.is_ready = True
            return self.status()
        return self.train_all(hours=96)

    def status(self) -> dict[str, Any]:
        return {
            "is_ready": self.is_ready,
            "trained_at": self.trained_at,
            "data_source": "SIMULATED_TRAINING_SET",
            "models": {
                "traffic": {"name": self.traffic.name, "metrics": self.traffic.metrics},
                "flood": {"name": self.flood.name, "metrics": self.flood.metrics},
                "pollution": {"name": self.pollution.name, "metrics": self.pollution.metrics},
                "energy": {"name": self.energy.name, "metrics": self.energy.metrics},
            },
        }


_registry: ModelRegistry | None = None


def get_model_registry() -> ModelRegistry:
    global _registry
    if _registry is None:
        _registry = ModelRegistry()
    return _registry
