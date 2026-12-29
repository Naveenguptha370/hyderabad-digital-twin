"""Unit tests for water demand estimator."""

from app.services.water_demand import estimate_water_demand_mld


def test_water_demand_scales_with_heat():
    cool = estimate_water_demand_mld(200_000, 24.0)
    hot = estimate_water_demand_mld(200_000, 38.0)
    assert hot["demand_mld"] > cool["demand_mld"]
