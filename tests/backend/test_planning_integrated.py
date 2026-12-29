"""Integration test verifying /api/v1/planning/* routes are mounted on main app."""


def test_planning_routes_mounted(client):
    assert client.get("/api/v1/planning/uhi").status_code == 200
    assert client.get("/api/v1/planning/green-corridors").status_code == 200
    assert client.get("/api/v1/planning/ev-charging").status_code == 200
    assert client.get("/api/v1/planning/transit-shift").status_code == 200
    assert client.get("/api/v1/planning/drainage-roi").status_code == 200
