"""Unit tests for traffic corridor summary stats."""

from app.services.traffic_stats import summarize_corridor_stats


def test_summarize_corridor_stats_identifies_worst_zone():
    zones = [
        {"code": "HITEC", "traffic": {"vehicle_count": 1500, "avg_speed_kmph": 22.0, "congestion_index": 76.0}},
        {"code": "JUBI", "traffic": {"vehicle_count": 900, "avg_speed_kmph": 40.0, "congestion_index": 38.0}},
    ]
    res = summarize_corridor_stats(zones)
    assert res["total_vehicles"] == 2400
    assert res["bottleneck_count"] == 1
    assert res["worst_zone"] == "HITEC"
