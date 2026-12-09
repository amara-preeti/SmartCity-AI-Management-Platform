"""Tests for PATCH /auth/me and POST /auth/change-password."""
import pytest
from unittest.mock import AsyncMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.core.security import verify_password
from app.main import app


@pytest.mark.asyncio
async def test_update_profile_me(async_client: AsyncClient, test_citizen_user, mock_db_session):
    mock_db_session.refresh = AsyncMock()
    app.dependency_overrides[get_current_user] = lambda: test_citizen_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.patch(
            "/api/v1/auth/me",
            json={"full_name": "Updated Citizen", "phone": "555-9999"},
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["full_name"] == "Updated Citizen"
        assert data["phone"] == "555-9999"
    finally:
        app.dependency_overrides.clear()


@pytest.mark.asyncio
async def test_change_password_validates_current_password(async_client: AsyncClient, test_citizen_user, mock_db_session):
    app.dependency_overrides[get_current_user] = lambda: test_citizen_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        bad_resp = await async_client.post(
            "/api/v1/auth/change-password",
            json={"current_password": "WrongPassword1", "new_password": "NewStrongPassword1"},
        )
        assert bad_resp.status_code == 400

        ok_resp = await async_client.post(
            "/api/v1/auth/change-password",
            json={"current_password": "CitizenPass123", "new_password": "NewStrongPassword1"},
        )
        assert ok_resp.status_code == 200
        assert verify_password("NewStrongPassword1", test_citizen_user.hashed_password)
    finally:
        app.dependency_overrides.clear()
