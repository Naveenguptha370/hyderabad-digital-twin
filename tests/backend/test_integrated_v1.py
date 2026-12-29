"""End-to-end integration tests for all newly wired v1 API routers."""


def test_all_new_v1_routers_integrated(client, admin_headers):
    assert client.get("/api/v1/alerts").status_code == 200
    assert client.get("/api/v1/exports/traffic.csv").status_code == 200
    assert client.get("/api/v1/zones-compare?codes=HITEC,CHAR").status_code == 200
    assert client.get("/api/v1/models/explain").status_code == 200
    assert client.get("/api/v1/advisors/energy").status_code == 200
    assert client.get("/api/v1/advisors/flood").status_code == 200

    diag = client.get("/api/v1/admin/db-diagnostics", headers=admin_headers)
    assert diag.status_code == 200
    assert diag.json()["engine"] == "sqlite"
    assert diag.json()["integrity_check"].lower() == "ok"
