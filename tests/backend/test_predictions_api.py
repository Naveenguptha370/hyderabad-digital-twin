"""Tests for ML forecast, model status, and retrain RBAC API endpoints."""


def test_models_status_and_forecast(client, viewer_headers):
    status = client.get("/api/v1/models/status")
    assert status.status_code == 200
    assert status.json()["is_ready"] is True

    forecast = client.post(
        "/api/v1/predictions/forecast",
        json={"zone_code": "HITEC", "horizon_hours": 3, "rainfall_mm_hr": 15.0},
    )
    assert forecast.status_code == 200
    data = forecast.json()
    assert data["data_source"] == "PREDICTED"
    assert data["zone_code"] == "HITEC"
    assert "traffic" in data and "flood" in data

    denied = client.post("/api/v1/models/retrain", headers=viewer_headers)
    assert denied.status_code == 403
