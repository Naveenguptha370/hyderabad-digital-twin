"""End-to-end integration tests for wired insights API endpoints."""


def test_insights_router_wired_in_main_app(client):
    assert client.get("/api/v1/insights/aqi-advisory?aqi=180").status_code == 200
    assert client.get("/api/v1/insights/traffic-stats").status_code == 200
    assert client.get("/api/v1/insights/presets").status_code == 200
    assert client.get("/api/v1/insights/emergency-coverage").status_code == 200
