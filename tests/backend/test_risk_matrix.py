"""Unit tests for composite risk matrix calculator."""

from app.services.risk_matrix import compute_zone_risk_matrix


def test_risk_matrix_orders_highest_risk_first():
    sample = {
        "zones": [
            {"code": "LOW", "name": "Low", "traffic": {"congestion_index": 20}, "flood": {"waterlogging_depth_cm": 0}, "pollution": {"aqi": 60}, "energy": {"load_factor": 0.4}},
            {"code": "HIGH", "name": "High", "traffic": {"congestion_index": 90}, "flood": {"waterlogging_depth_cm": 35}, "pollution": {"aqi": 240}, "energy": {"load_factor": 0.96}},
        ]
    }
    matrix = compute_zone_risk_matrix(sample)
    assert matrix[0]["code"] == "HIGH"
    assert matrix[0]["grade"] == "critical"
    assert matrix[1]["grade"] == "low"
