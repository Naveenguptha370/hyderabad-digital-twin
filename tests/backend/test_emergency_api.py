"""Tests for emergency incident creation and routing API endpoints."""


def test_emergency_incidents_and_create(client):
    listing = client.get("/api/v1/emergency/incidents")
    assert listing.status_code == 200
    assert len(listing.json()["incidents"]) >= 3
    assert len(listing.json()["stations"]) >= 6

    created = client.post(
        "/api/v1/emergency/incidents",
        json={
            "zone_id": 1,
            "incident_type": "fire",
            "severity": "critical",
            "title": "Simulated substation fire alert",
            "blocked_zones": ["MADH"],
        },
    )
    assert created.status_code == 201
    assert created.json()["route"]["reachable"] is True
