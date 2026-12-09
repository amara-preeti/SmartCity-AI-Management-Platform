"""Tests for HTTP security response headers and restricted CORS settings."""
import pytest
from httpx import AsyncClient
from app.core.config import settings


@pytest.mark.asyncio
async def test_security_headers_present_on_responses(async_client: AsyncClient):
    resp = await async_client.get("/api/v1/health")
    assert resp.status_code == 200
    assert resp.headers.get("x-content-type-options") == "nosniff"
    assert resp.headers.get("x-frame-options") == "DENY"
    assert resp.headers.get("referrer-policy") == "strict-origin-when-cross-origin"
    assert "geolocation=()" in (resp.headers.get("permissions-policy") or "")


def test_cors_defaults_are_explicit():
    assert "*" not in settings.CORS_ALLOW_METHODS
    assert "*" not in settings.CORS_ALLOW_HEADERS
    assert "Authorization" in settings.CORS_ALLOW_HEADERS
