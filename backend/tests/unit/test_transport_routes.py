"""Tests for transport disruption creation and resolution."""
import uuid
import pytest
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_create_and_resolve_disruption(async_client: AsyncClient, test_officer_user, mock_db_session):
    disruption = SimpleNamespace(id=uuid.uuid4(), is_resolved=False, end_time=None)
    res_mock = MagicMock()
    res_mock.scalar_one_or_none.return_value = disruption
    mock_db_session.execute = AsyncMock(return_value=res_mock)

    app.dependency_overrides[get_current_user] = lambda: test_officer_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        created = await async_client.post(
            "/api/v1/transport/disruptions",
            json={
                "route_id": str(uuid.uuid4()),
                "title": "Signal fault on Line 2",
                "description": "Expect 15 minute headway delays",
                "disruption_type": "delay",
            },
        )
        assert created.status_code == 201

        resolved = await async_client.patch(f"/api/v1/transport/disruptions/{disruption.id}/resolve")
        assert resolved.status_code == 200
        assert resolved.json()["is_resolved"] is True
        assert disruption.end_time is not None
    finally:
        app.dependency_overrides.clear()
