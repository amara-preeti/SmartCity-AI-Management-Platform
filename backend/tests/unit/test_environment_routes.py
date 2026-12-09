"""Tests for environment air quality ingestion endpoint."""
import uuid
import pytest
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_create_air_quality_reading_validates_aqi(async_client: AsyncClient, test_officer_user, mock_db_session):
    app.dependency_overrides[get_current_user] = lambda: test_officer_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        bad = await async_client.post(
            "/api/v1/environment/readings",
            json={"sensor_id": str(uuid.uuid4()), "aqi": 750},
        )
        assert bad.status_code == 422

        good = await async_client.post(
            "/api/v1/environment/readings",
            json={"sensor_id": str(uuid.uuid4()), "aqi": 84.5, "pm25": 22.1, "humidity_pct": 55.0},
        )
        assert good.status_code == 201
        assert good.json()["aqi"] == 84.5
    finally:
        app.dependency_overrides.clear()
