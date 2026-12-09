"""Tests for analytics complaint trend endpoint across date string/datetime rows."""
import pytest
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_complaint_trend_handles_sqlite_str_and_postgres_dt(async_client: AsyncClient, test_admin_user, mock_db_session):
    row1 = SimpleNamespace(day="2026-12-01", count=3)
    row2 = SimpleNamespace(day=datetime(2026, 12, 2, tzinfo=timezone.utc), count=5)
    res_mock = MagicMock()
    res_mock.all.return_value = [row1, row2]
    mock_db_session.execute = AsyncMock(return_value=res_mock)
    mock_db_session.get_bind = MagicMock(return_value=SimpleNamespace(dialect=SimpleNamespace(name="sqlite")))

    app.dependency_overrides[get_current_user] = lambda: test_admin_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.get("/api/v1/analytics/complaints/trend", params={"days": 7})
        assert resp.status_code == 200
        assert resp.json() == [
            {"date": "2026-12-01", "count": 3},
            {"date": "2026-12-02", "count": 5},
        ]
    finally:
        app.dependency_overrides.clear()
