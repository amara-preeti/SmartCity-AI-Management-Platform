"""Tests for is_anomaly filtering on water and energy readings endpoints."""
import pytest
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_water_and_energy_anomaly_filters(async_client: AsyncClient, test_officer_user, mock_db_session):
    count_mock = MagicMock()
    count_mock.scalar_one.return_value = 0
    items_mock = MagicMock()
    items_mock.scalars.return_value.all.return_value = []
    mock_db_session.execute = AsyncMock(side_effect=[count_mock, items_mock, count_mock, items_mock])

    app.dependency_overrides[get_current_user] = lambda: test_officer_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        r1 = await async_client.get("/api/v1/water/readings", params={"is_anomaly": True})
        assert r1.status_code == 200
        assert r1.json() == {"items": [], "total": 0}

        r2 = await async_client.get("/api/v1/energy/readings", params={"is_anomaly": True})
        assert r2.status_code == 200
        assert r2.json() == {"items": [], "total": 0}
    finally:
        app.dependency_overrides.clear()
