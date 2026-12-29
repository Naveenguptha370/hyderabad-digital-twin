"""Tests for k-fold cross-validation evaluation utilities."""

import numpy as np
import pytest

from app.ml.evaluation import evaluate_regressor_cv


def test_evaluate_regressor_cv_returns_expected_metrics():
    rng = np.random.default_rng(7)
    X = rng.normal(size=(60, 4))
    y = X[:, 0] * 3.0 + X[:, 1] * 1.5 + rng.normal(scale=0.2, size=60)
    report = evaluate_regressor_cv(X, y, n_splits=4)
    assert report["n_splits"] == 4
    assert report["samples"] == 60
    assert report["r2_mean"] > 0.5
    assert report["mae_mean"] >= 0.0


def test_evaluate_regressor_cv_rejects_too_few_samples():
    X = np.zeros((2, 3))
    y = np.zeros(2)
    with pytest.raises(ValueError, match="Need at least"):
        evaluate_regressor_cv(X, y, n_splits=5)
