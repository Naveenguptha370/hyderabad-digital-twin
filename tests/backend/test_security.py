"""Tests for password hashing, JWT tokens, and in-process rate limiter."""

from app.core.security import (
    InProcessRateLimiter,
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)


def test_password_hash_and_verify():
    hashed = hash_password("StrongPass@2026")
    assert hashed.startswith("pbkdf2_sha256$")
    assert verify_password("StrongPass@2026", hashed) is True
    assert verify_password("WrongPass", hashed) is False


def test_jwt_roundtrip():
    token = create_access_token("tester@hyderabaddt.local", "analyst", expires_minutes=10)
    payload = decode_access_token(token)
    assert payload["sub"] == "tester@hyderabaddt.local"
    assert payload["role"] == "analyst"


def test_rate_limiter_blocks_excess_requests():
    limiter = InProcessRateLimiter(max_requests=3, window_seconds=60)
    assert limiter.allow("ip-1") is True
    assert limiter.allow("ip-1") is True
    assert limiter.allow("ip-1") is True
    assert limiter.allow("ip-1") is False
    assert limiter.allow("ip-2") is True
