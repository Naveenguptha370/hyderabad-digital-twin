"""Tests for traffic, flood, pollution, and energy ML models and uncertainty."""

from app.ml.model_registry import get_model_registry


def test_all_four_ml_models_predict_with_uncertainty():
    reg = get_model_registry()
    assert reg.is_ready is True

    tr = reg.traffic.predict(9, 1, 1800, 5.0, 0.88, 215000)
    assert tr["data_source"] == "PREDICTED"
    assert 5.0 <= tr["predicted_value"] <= 99.0
    assert 0.0 <= tr["confidence"] <= 1.0

    fl = reg.flood.predict(28.0, 80.0, 506.0, 0.41, 0.94, 9.0)
    assert fl["data_source"] == "PREDICTED"
    assert fl["predicted_value"] >= 0.0
    assert 0.0 <= fl["flood_probability"] <= 1.0

    po = reg.pollution.predict(18, 2, 1600, 0.0, 6.0, 32.0, 12.0, 0.90)
    assert po["data_source"] == "PREDICTED"
    assert po["predicted_aqi"] >= 15.0

    en = reg.energy.predict(15, 2, 35.0, 0.0, 215000, 240.0)
    assert en["data_source"] == "PREDICTED"
    assert en["predicted_value"] > 0
