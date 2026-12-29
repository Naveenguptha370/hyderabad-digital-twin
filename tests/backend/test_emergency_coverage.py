"""Unit tests for emergency station coverage analyzer."""

from app.services.emergency_coverage import analyze_emergency_coverage


def test_emergency_coverage_calculates_sla():
    report = analyze_emergency_coverage(["SECN", "HITEC"], ["MADH", "BANJ", "UPPL"], sla_minutes=20.0)
    assert report["total_zones"] == 3
    assert 0.0 <= report["coverage_pct"] <= 100.0
    assert report["data_source"] == "SIMULATED"
