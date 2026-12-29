"""Unit tests for wind-dilution PM2.5 dispersion estimator."""

from app.services.dispersion import estimate_wind_dispersed_pm25


def test_dispersion_reduces_pm25_with_wind_and_rain():
    calm = estimate_wind_dispersed_pm25(100.0, 5.0, 0.0)
    stormy = estimate_wind_dispersed_pm25(100.0, 20.0, 15.0)
    assert stormy["adjusted_pm25"] < calm["adjusted_pm25"]
