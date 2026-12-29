"""Unit tests for Z-score telemetry anomaly detector."""

from app.services.anomaly import detect_zscore_anomalies


def test_detect_zscore_anomalies_flags_spike():
    series = [10.0, 11.0, 9.5, 10.2, 10.8, 9.9, 10.1, 45.0]
    found = detect_zscore_anomalies(series, threshold=2.0)
    assert len(found) == 1
    assert found[0]["index"] == 7
    assert found[0]["direction"] == "spike"


def test_detect_zscore_anomalies_handles_flat_and_short_series():
    assert detect_zscore_anomalies([5.0, 5.0]) == []
    assert detect_zscore_anomalies([5.0, 5.0, 5.0, 5.0]) == []
