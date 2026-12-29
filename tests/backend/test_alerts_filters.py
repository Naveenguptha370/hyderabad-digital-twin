"""Tests for severity and domain filtering on GET /api/v1/alerts."""


def test_alerts_endpoint_supports_severity_and_domain_filters(client):
    all_res = client.get("/api/v1/alerts")
    assert all_res.status_code == 200
    assert all_res.json()["data_source"] == "SIMULATED"

    sev_res = client.get("/api/v1/alerts?severity=critical")
    assert sev_res.status_code == 200
    for item in sev_res.json()["items"]:
        assert item["severity"] == "critical"

    dom_res = client.get("/api/v1/alerts?domain=flood")
    assert dom_res.status_code == 200
    for item in dom_res.json()["items"]:
        assert item["domain"] == "flood"
