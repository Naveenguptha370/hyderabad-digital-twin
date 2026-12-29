"""Cross-validation and residual diagnostics for Hyderabad Digital Twin ML models."""

from __future__ import annotations

from typing import Any

import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import KFold, cross_val_score


def evaluate_regressor_cv(
    X: np.ndarray,
    y: np.ndarray,
    n_splits: int = 5,
    random_state: int = 42,
) -> dict[str, Any]:
    """Run deterministic k-fold cross-validation reporting MAE and R2 mean/std."""
    if len(X) < n_splits:
        raise ValueError(f"Need at least {n_splits} samples for {n_splits}-fold CV.")
    cv = KFold(n_splits=n_splits, shuffle=True, random_state=random_state)
    model = RandomForestRegressor(n_estimators=40, max_depth=10, random_state=random_state, n_jobs=1)

    neg_mae = cross_val_score(model, X, y, cv=cv, scoring="neg_mean_absolute_error")
    r2_scores = cross_val_score(model, X, y, cv=cv, scoring="r2")

    return {
        "n_splits": n_splits,
        "samples": int(len(X)),
        "mae_mean": round(float(-neg_mae.mean()), 3),
        "mae_std": round(float(neg_mae.std()), 3),
        "r2_mean": round(float(r2_scores.mean()), 4),
        "r2_std": round(float(r2_scores.std()), 4),
        "data_source": "SIMULATED_TRAINING_SET",
    }
