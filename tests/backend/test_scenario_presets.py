"""Unit tests for curated urban scenario presets."""

from app.services.scenario_presets import list_scenario_presets


def test_scenario_presets_have_valid_multipliers():
    presets = list_scenario_presets()
    assert len(presets) >= 4
    for p in presets:
        assert 0.0 <= p["rainfall_multiplier"] <= 5.0
        assert 0.2 <= p["vehicle_multiplier"] <= 3.0
        assert p["name"]
