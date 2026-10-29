"""Unit tests for traffic management API."""
import pytest
from httpx import AsyncClient
from unittest.mock import AsyncMock, MagicMock
from app.core.deps import get_db, get_current_user
from app.main import app
from app.models.user import User


@pytest.mark.asyncio
async def test_get_traffic_observations_empty(async_client: AsyncClient, test_officer_user: User, mock_db_session):
    result_mock = MagicMock()
    result_mock.scalars.return_value.all.return_value = []
    mock_db_session.execute = AsyncMock(return_value=result_mock)

    app.dependency_overrides[get_current_user] = lambda: test_officer_user
    app.dependency_overrides[get_db] = lambda: mock_db_session

    try:
        response = await async_client.get("/api/v1/traffic/observations", headers={"Authorization": "Bearer token"})
        assert response.status_code == 200
        assert response.json() == []
    finally:
        app.dependency_overrides.pop(get_current_user, None)
        app.dependency_overrides.pop(get_db, None)
