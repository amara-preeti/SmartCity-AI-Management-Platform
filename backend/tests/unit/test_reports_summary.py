"""Tests for traffic and waste report summaries."""
import pytest
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_traffic_and_waste_reports(async_client: AsyncClient, test_admin_user, mock_db_session):
    lvl_mock = MagicMock()
    lvl_mock.all.return_value = [("moderate", 5), ("heavy", 2)]
    inc_mock = MagicMock()
    inc_mock.all.return_value = [("high", 3)]
    zone_mock = MagicMock()
    zone_mock.all.return_value = [("north", 4), (None, 1)]
    urgent_mock = MagicMock()
    urgent_mock.scalar_one.return_value = 2
    mock_db_session.execute = AsyncMock(side_effect=[lvl_mock, inc_mock, zone_mock, urgent_mock])

    app.dependency_overrides[get_current_user] = lambda: test_admin_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        r_traffic = await async_client.get("/api/v1/reports/summary", params={"report_type": "traffic"})
        assert r_traffic.status_code == 200
        assert r_traffic.json()["by_congestion_level"] == {"moderate": 5, "heavy": 2}

        r_waste = await async_client.get("/api/v1/reports/summary", params={"report_type": "waste"})
        assert r_waste.status_code == 200
        assert r_waste.json()["bins_needing_collection"] == 2
        assert r_waste.json()["by_zone"]["unassigned"] == 1
    finally:
        app.dependency_overrides.clear()
