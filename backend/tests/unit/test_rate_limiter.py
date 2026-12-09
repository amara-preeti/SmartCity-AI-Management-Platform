"""Tests for SlidingWindowRateLimiter."""
from app.middleware.rate_limiter import SlidingWindowRateLimiter


def test_rate_limiter_enforces_limit_and_recovers():
    limiter = SlidingWindowRateLimiter(max_requests=2, window_seconds=1)
    assert limiter.allow("10.0.0.1") is True
    assert limiter.remaining("10.0.0.1") == 1
    assert limiter.allow("10.0.0.1") is True
    assert limiter.allow("10.0.0.1") is False
    assert limiter.allow("10.0.0.2") is True
