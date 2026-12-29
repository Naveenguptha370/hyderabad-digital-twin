"""End-to-end test confirming /api/v1/sustainability/* routes are mounted on main app."""


def test_sustainability_routes_integrated(client):
    for name in ("water", "waste", "noise", "walkability", "carbon", "resilience"):
        res = client.get(f"/api/v1/sustainability/{name}")
        assert res.status_code == 200
        assert len(res.json()["items"]) == 12
