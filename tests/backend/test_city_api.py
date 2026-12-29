"""Tests for city zones, locations, RBAC, and unified snapshot API."""


def test_zones_and_snapshot(client):
    zones = client.get("/api/v1/zones")
    assert zones.status_code == 200
    assert len(zones.json()) == 12

    snap = client.get("/api/v1/snapshot")
    assert snap.status_code == 200
    assert snap.json()["data_source"] == "SIMULATED"
    assert snap.json()["zone_count"] == 12

    missing = client.get("/api/v1/zones/UNKNOWN")
    assert missing.status_code == 404


def test_create_location_enforces_rbac(client, admin_headers, viewer_headers):
    payload = {
        "zone_id": 1,
        "name": "Test Metro Sensor",
        "location_type": "sensor",
        "latitude": 17.445,
        "longitude": 78.38,
        "capacity": 1,
    }
    denied = client.post("/api/v1/locations", json=payload, headers=viewer_headers)
    assert denied.status_code == 403

    ok = client.post("/api/v1/locations", json=payload, headers=admin_headers)
    assert ok.status_code == 201
    assert ok.json()["name"] == "Test Metro Sensor"
