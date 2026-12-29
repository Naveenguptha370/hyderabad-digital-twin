"""Unit tests for solar potential estimator."""

from app.services.solar_estimator import estimate_solar_upside


def test_estimate_solar_upside_positive_gap():
    res = estimate_solar_upside(200.0, 20.0, target_ratio=0.30)
    assert res["additional_solar_mw"] == 40.0
    assert res["estimated_annual_co2_offset_tons"] > 0
    assert res["data_source"] == "PREDICTED"
