"""Tests for CSV report export and complaints report summary."""
import pytest
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_export_complaints_csv(async_client: AsyncClient, test_admin_user, mock_db_session):
    status_mock = MagicMock()
    status_mock.all.return_value = [("submitted", 4), ("resolved", 2)]
    cat_mock = MagicMock()
    cat_mock.all.return_value = [("water_supply", 6)]
    mock_db_session.execute = AsyncMock(side_effect=[status_mock, cat_mock])

    app.dependency_overrides[get_current_user] = lambda: test_admin_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.get("/api/v1/reports/export", params={"report_type": "complaints"})
        assert resp.status_code == 200
        assert "text/csv" in resp.headers["content-type"]
        assert "by_status,submitted,4" in resp.text
        assert "by_category,water_supply,6" in resp.text
    finally:
        app.dependency_overrides.clear()
