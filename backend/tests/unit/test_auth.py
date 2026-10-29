"""Unit tests for auth endpoints and validation."""
import pytest
from httpx import AsyncClient
from unittest.mock import AsyncMock, patch, MagicMock
from app.core.deps import get_db
from app.main import app


@pytest.mark.asyncio
async def test_register_validation_failure(async_client: AsyncClient):
    # Missing uppercase and digits
    payload = {
        "email": "invalid@example.com",
        "full_name": "Test User",
        "password": "password",
        "role": "citizen"
    }
    response = await async_client.post("/api/v1/auth/register", json=payload)
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_register_success(async_client: AsyncClient, mock_db_session):
    # Mock db to return no existing user
    result_mock = MagicMock()
    result_mock.scalar_one_or_none.return_value = None
    mock_db_session.execute = AsyncMock(return_value=result_mock)
    mock_db_session.refresh = AsyncMock()

    app.dependency_overrides[get_db] = lambda: mock_db_session

    try:
        payload = {
            "email": "newuser@example.com",
            "full_name": "New Valid User",
            "password": "ValidPassword123",
            "role": "citizen"
        }
        response = await async_client.post("/api/v1/auth/register", json=payload)
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == "newuser@example.com"
        assert data["full_name"] == "New Valid User"
        assert data["role"] == "citizen"
    finally:
        app.dependency_overrides.pop(get_db, None)
