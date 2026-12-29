"""Unit tests for EV charging estimator."""

from app.services.ev_charging import estimate_ev_station_needs


def test_estimate_ev_station_needs_checks_headroom():
    ok = estimate_ev_station_needs(1400, 0.25, 5.0)
    assert ok["ev_vehicles"] == 350
    assert ok["feasible_without_upgrade"] is True

    tight = estimate_ev_station_needs(1400, 0.80, 0.2)
    assert tight["feasible_without_upgrade"] is False
