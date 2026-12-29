"""Unit tests for drainage upgrade benefit estimator."""

from app.services.drainage_roi import estimate_drainage_upgrade


def test_drainage_upgrade_reduces_waterlogging():
    res = estimate_drainage_upgrade(28.0, 0.42, 40.0)
    assert res["projected_depth_cm"] < res["current_depth_cm"]
    assert res["depth_reduction_cm"] > 0
