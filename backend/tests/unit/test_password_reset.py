"""Tests for password reset confirmation endpoint."""
import pytest
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db
from app.core.security import create_password_reset_token, verify_password
from app.main import app


@pytest.mark.asyncio
async def test_confirm_password_reset_rejects_invalid_token(async_client: AsyncClient, mock_db_session):
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.post(
            "/api/v1/auth/reset-password/confirm",
            json={"token": "invalid.jwt.token", "new_password": "NewPassword123"},
        )
        assert resp.status_code == 400
    finally:
        app.dependency_overrides.clear()


@pytest.mark.asyncio
async def test_confirm_password_reset_updates_hash(async_client: AsyncClient, mock_db_session):
    user = SimpleNamespace(email="citizen@smartcity.gov", is_active=True, hashed_password="old")
    res_mock = MagicMock()
    res_mock.scalar_one_or_none.return_value = user
    mock_db_session.execute = AsyncMock(return_value=res_mock)

    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        token = create_password_reset_token("citizen@smartcity.gov")
        resp = await async_client.post(
            "/api/v1/auth/reset-password/confirm",
            json={"token": token, "new_password": "NewPassword123"},
        )
        assert resp.status_code == 200
        assert verify_password("NewPassword123", user.hashed_password)
    finally:
        app.dependency_overrides.clear()
