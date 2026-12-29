"""Unit tests for green corridor prioritization helper."""

from app.services.green_cover_advisor import recommend_green_corridors


def test_recommend_green_corridors_filters_and_sorts():
    zones = [
        {"code": "CHAR", "name": "Charminar", "green_cover_pct": 9.0},
        {"code": "JUBI", "name": "Jubilee Hills", "green_cover_pct": 32.0},
        {"code": "KUKT", "name": "Kukatpally", "green_cover_pct": 11.0},
    ]
    recs = recommend_green_corridors(zones, target_green_pct=25.0)
    assert len(recs) == 2
    assert recs[0]["code"] == "CHAR"
