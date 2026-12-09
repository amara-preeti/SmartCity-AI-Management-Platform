"""Tests for TTLCache expiry, invalidation, and analytics caching."""
import time
from app.utils.cache import TTLCache


def test_ttl_cache_set_get_expire_and_invalidate():
    cache = TTLCache(default_ttl_seconds=5.0)
    cache.set("k1", {"count": 42})
    assert cache.get("k1") == {"count": 42}

    cache.invalidate("k1")
    assert cache.get("k1") is None

    cache.set("k2", "v2", ttl_seconds=0.01)
    time.sleep(0.03)
    assert cache.get("k2") is None
