"""Unit tests for grid carbon intensity estimator."""

from app.services.carbon_intensity import compute_grid_carbon_intensity


def test_carbon_intensity_drops_with_renewables():
    high_ren = compute_grid_carbon_intensity(0.65)
    low_ren = compute_grid_carbon_intensity(0.10)
    assert high_ren["gco2_per_kwh"] < low_ren["gco2_per_kwh"]
    assert high_ren["tier"] == "clean"
