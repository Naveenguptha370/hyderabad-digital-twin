"""Unit tests for urban resilience score."""

from app.services.resilience import compute_resilience_score


def test_resilience_score_rates_strong_vs_vulnerable():
    strong = compute_resilience_score(582.0, 0.80, 32.0, 0.45)
    weak = compute_resilience_score(505.0, 0.35, 9.0, 0.12)
    assert strong["resilience_score"] > weak["resilience_score"]
    assert weak["rating"] == "vulnerable"
