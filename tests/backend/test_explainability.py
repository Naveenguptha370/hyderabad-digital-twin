"""Unit tests for Explainable AI feature-importance extraction."""

from app.ml.explainability import (
    ENERGY_FEATURE_NAMES,
    FLOOD_FEATURE_NAMES,
    POLLUTION_FEATURE_NAMES,
    TRAFFIC_FEATURE_NAMES,
    extract_feature_importances,
)
from app.ml.model_registry import get_model_registry


def test_extract_feature_importances_sums_near_one():
    reg = get_model_registry()
    assert reg.is_ready is True
    for est, names in (
        (reg.traffic.model, TRAFFIC_FEATURE_NAMES),
        (reg.flood.depth_model, FLOOD_FEATURE_NAMES),
        (reg.pollution.model, POLLUTION_FEATURE_NAMES),
        (reg.energy.model, ENERGY_FEATURE_NAMES),
    ):
        ranked = extract_feature_importances(est, names)
        assert len(ranked) == len(names)
        assert ranked[0]["importance"] >= ranked[-1]["importance"]
        total = sum(item["importance"] for item in ranked)
        assert 0.98 <= total <= 1.02
