"""Tests for resolving traffic incidents."""
import uuid
import pytest
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_resolve_traffic_incident(async_client: AsyncClient, test_officer_user, mock_db_session):
    inc = SimpleNamespace(id=uuid.uuid4(), is_resolved=False, resolved_at=None)
    res_mock = MagicMock()
    res_mock.scalar_one_or_none.return_value = inc
    mock_db_session.execute = AsyncMock(return_value=res_mock)

    app.dependency_overrides[get_current_user] = lambda: test_officer_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.patch(f"/api/v1/traffic/incidents/{inc.id}/resolve")
        assert resp.status_code == 200
        assert resp.json()["is_resolved"] is True
        assert inc.resolved_at is not None
    finally:
        app.dependency_overrides.clear()
