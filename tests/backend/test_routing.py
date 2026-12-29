"""Tests for Dijkstra emergency routing and blocked-zone detour logic."""

from app.services.routing import compute_shortest_route, haversine_km


def test_route_and_detour():
    direct = compute_shortest_route("GACH", "SECN")
    assert direct["reachable"] is True
    assert direct["distance_km"] > 0
    assert direct["priority_eta_minutes"] < direct["eta_minutes"]

    detour = compute_shortest_route("GACH", "SECN", blocked_zones=["BEGM", "HUSS"])
    assert detour["reachable"] is True
    assert "BEGM" not in detour["path_codes"]


def test_haversine_distance_reasonable():
    # HITEC City to Charminar ~13-16 km straight line
    dist = haversine_km(17.4435, 78.3772, 17.3616, 78.4747)
    assert 10.0 <= dist <= 18.0
