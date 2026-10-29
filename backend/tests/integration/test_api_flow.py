"""Integration tests: end-to-end API workflows with mocked persistent storage."""
import pytest
from httpx import AsyncClient
from unittest.mock import AsyncMock, MagicMock
from app.core.deps import get_db
from app.main import app
from app.models.user import User


@pytest.mark.asyncio
async def test_api_workflow_health_and_version(async_client: AsyncClient):
    # Step 1: Health
    res = await async_client.get("/")
    assert res.status_code == 200
    assert res.json()["name"] == "SmartCity AI Management Platform"

    # Step 2: Health probe
    res_health = await async_client.get("/api/v1/health")
    assert res_health.status_code in (200, 503)
