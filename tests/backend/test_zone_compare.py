"""Unit tests for multi-zone side-by-side comparison helper."""

import pytest

from app.services.zone_compare import compare_zones


def test_compare_zones_filters_and_formats():
    sample = {
        "zones": [
            {
                "code": "HITEC",
                "name": "HITEC City",
                "category": "IT Corridor",
                "population": 215000,
                "elevation_m": 562.0,
                "green_cover_pct": 14.0,
                "traffic": {"congestion_index": 72.0},
                "flood": {"waterlogging_depth_cm": 4.0},
                "pollution": {"aqi": 118.0},
                "energy": {"demand_mw": 240.0},
            },
            {
                "code": "CHAR",
                "name": "Charminar",
                "category": "Heritage Core",
                "population": 265000,
                "elevation_m": 506.0,
                "green_cover_pct": 9.0,
                "traffic": {"congestion_index": 81.0},
                "flood": {"waterlogging_depth_cm": 19.0},
                "pollution": {"aqi": 152.0},
                "energy": {"demand_mw": 158.0},
            },
        ]
    }
    res = compare_zones(sample, ["hitec", "CHAR"])
    assert res["compared_count"] == 2
    assert res["data_source"] == "SIMULATED"


def test_compare_zones_raises_on_empty_match():
    with pytest.raises(ValueError, match="No matching"):
        compare_zones({"zones": []}, ["NOPE"])
