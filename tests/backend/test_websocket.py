"""Tests for live WebSocket telemetry endpoint."""


def test_websocket_emits_simulated_snapshot(client):
    with client.websocket_connect("/ws/telemetry") as ws:
        msg = ws.receive_json()
        assert msg["type"] == "snapshot"
        assert msg["payload"]["city"] == "Hyderabad"
        assert msg["payload"]["data_source"] == "SIMULATED"
        assert msg["payload"]["zone_count"] == 12
