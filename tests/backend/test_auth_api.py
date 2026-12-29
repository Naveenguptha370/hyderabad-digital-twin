"""Tests for authentication registration, login, and protected /me endpoint."""


def test_register_login_and_me_flow(client):
    reg = client.post(
        "/api/v1/auth/register",
        json={
            "email": "newplanner@hyderabaddt.local",
            "full_name": "New Planner",
            "password": "SafePassword123!",
            "role": "analyst",
        },
    )
    assert reg.status_code == 201
    token = reg.json()["access_token"]

    me = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["email"] == "newplanner@hyderabaddt.local"

    bad = client.post(
        "/api/v1/auth/login",
        json={"email": "newplanner@hyderabaddt.local", "password": "wrong"},
    )
    assert bad.status_code == 401


def test_me_requires_auth(client):
    res = client.get("/api/v1/auth/me")
    assert res.status_code == 401
