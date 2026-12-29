"""Edge-case regression tests for simulation bounds, routing, and API errors."""


def test_invalid_simulation_multiplier_rejected(client):
    res = client.post(
        "/api/v1/simulations/run",
        json={"name": "Invalid", "rainfall_multiplier": 99.0},
    )
    assert res.status_code == 422


def test_invalid_route_zone_returns_400(client):
    res = client.post(
        "/api/v1/emergency/route",
        json={"origin_zone": "NOPE", "destination_zone": "HITEC"},
    )
    assert res.status_code == 400


def test_unknown_zone_forecast_returns_404(client):
    res = client.post(
        "/api/v1/predictions/forecast",
        json={"zone_code": "NOPE", "horizon_hours": 2},
    )
    assert res.status_code == 404
