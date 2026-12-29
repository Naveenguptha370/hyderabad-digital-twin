"""Unit tests for traffic noise estimator."""

from app.services.noise_model import estimate_traffic_noise_dba


def test_traffic_noise_increases_with_volume():
    low = estimate_traffic_noise_dba(100, 30.0)
    high = estimate_traffic_noise_dba(2000, 35.0)
    assert high["noise_dba"] > low["noise_dba"]
