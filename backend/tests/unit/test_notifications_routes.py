"""Tests for notifications unread-count endpoint."""
import pytest
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_unread_notification_count(async_client: AsyncClient, test_citizen_user, mock_db_session):
    count_mock = MagicMock()
    count_mock.scalar_one.return_value = 7
    mock_db_session.execute = AsyncMock(return_value=count_mock)

    app.dependency_overrides[get_current_user] = lambda: test_citizen_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.get("/api/v1/notifications/unread-count")
        assert resp.status_code == 200
        assert resp.json() == {"unread_count": 7}
    finally:
        app.dependency_overrides.clear()
