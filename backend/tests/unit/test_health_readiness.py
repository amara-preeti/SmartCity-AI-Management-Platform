"""Tests for /api/v1/health/ready status codes and sanitized errors."""
import pytest
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db
from app.main import app


@pytest.mark.asyncio
async def test_readiness_returns_200_when_db_ok(async_client: AsyncClient, mock_db_session):
    mock_db_session.execute = AsyncMock(return_value=MagicMock())
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.get("/api/v1/health/ready")
        assert resp.status_code == 200
        assert resp.json() == {"status": "ready", "checks": {"database": "ok"}}
    finally:
        app.dependency_overrides.clear()


@pytest.mark.asyncio
async def test_readiness_returns_503_without_leaking_db_error(async_client: AsyncClient, mock_db_session):
    mock_db_session.execute = AsyncMock(side_effect=RuntimeError("password auth failed for postgres://secret"))
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.get("/api/v1/health/ready")
        assert resp.status_code == 503
        data = resp.json()
        assert data == {"status": "not_ready", "checks": {"database": "unavailable"}}
        assert "secret" not in str(data)
    finally:
        app.dependency_overrides.clear()
