"""Unit tests for rainfall intensity classifier."""

from app.services.rainfall_classifier import classify_rainfall_intensity


def test_classify_rainfall_intensity_buckets():
    assert classify_rainfall_intensity(0.0) == "dry"
    assert classify_rainfall_intensity(1.2) == "light"
    assert classify_rainfall_intensity(5.0) == "moderate"
    assert classify_rainfall_intensity(14.0) == "heavy"
    assert classify_rainfall_intensity(30.0) == "very_heavy"
    assert classify_rainfall_intensity(60.0) == "cloudburst"
