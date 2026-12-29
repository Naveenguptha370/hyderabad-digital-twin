"""Tests for audit log persistence and admin RBAC protection."""


def test_audit_logs_require_privileged_role(client, admin_headers, viewer_headers):
    denied = client.get("/api/v1/admin/audit-logs", headers=viewer_headers)
    assert denied.status_code == 403

    # Trigger an audited action
    client.post("/api/v1/assistant/query", json={"question": "Summarize city status"})

    ok = client.get("/api/v1/admin/audit-logs", headers=admin_headers)
    assert ok.status_code == 200
    assert len(ok.json()["items"]) >= 1
