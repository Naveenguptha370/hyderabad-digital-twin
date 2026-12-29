"""Unit tests for CSV telemetry export serialization."""

import pytest

from app.services.exports import snapshot_to_csv


def test_snapshot_to_csv_exports_all_domains():
    sample = {
        "zones": [
            {
                "code": "HITEC",
                "name": "HITEC City",
                "traffic": {"vehicle_count": 1500, "avg_speed_kmph": 28.0, "congestion_index": 64.0, "data_source": "SIMULATED"},
                "flood": {"rainfall_mm_hr": 5.0, "cumulative_6h_mm": 18.0, "drainage_load_ratio": 0.45, "waterlogging_depth_cm": 1.2, "flood_risk_level": "low", "data_source": "SIMULATED"},
                "pollution": {"pm25": 48.0, "pm10": 82.0, "no2": 32.0, "aqi": 94.0, "wind_speed_kmph": 9.5, "data_source": "SIMULATED"},
                "energy": {"demand_mw": 210.0, "peak_capacity_mw": 330.0, "solar_mw": 22.0, "renewable_ratio": 0.19, "load_factor": 0.64, "data_source": "SIMULATED"},
            }
        ]
    }
    for domain in ("traffic", "flood", "pollution", "energy"):
        text = snapshot_to_csv(sample, domain)
        lines = [line for line in text.strip().splitlines() if line]
        assert len(lines) == 2
        assert "HITEC" in lines[1]
        assert "SIMULATED" in lines[1]


def test_snapshot_to_csv_rejects_unknown_domain():
    with pytest.raises(ValueError, match="Unsupported export domain"):
        snapshot_to_csv({"zones": []}, "invalid")
