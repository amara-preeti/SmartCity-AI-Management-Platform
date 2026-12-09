"""Authorization tests for incident status updates."""
import uuid
import pytest
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_citizen_cannot_change_incident_status(async_client: AsyncClient, test_citizen_user, mock_db_session):
    incident = SimpleNamespace(id=uuid.uuid4(), status="reported", resolved_at=None)
    res_mock = MagicMock()
    res_mock.scalar_one_or_none.return_value = incident
    mock_db_session.execute = AsyncMock(return_value=res_mock)

    app.dependency_overrides[get_current_user] = lambda: test_citizen_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.post(
            f"/api/v1/incidents/{incident.id}/updates",
            json={"content": "Marking resolved", "status_changed_to": "resolved"},
        )
        assert resp.status_code == 403
        assert incident.status == "reported"
    finally:
        app.dependency_overrides.clear()


@pytest.mark.asyncio
async def test_officer_can_resolve_incident_sets_resolved_at(async_client: AsyncClient, test_officer_user, mock_db_session):
    incident = SimpleNamespace(id=uuid.uuid4(), status="responding", resolved_at=None)
    res_mock = MagicMock()
    res_mock.scalar_one_or_none.return_value = incident
    mock_db_session.execute = AsyncMock(return_value=res_mock)

    app.dependency_overrides[get_current_user] = lambda: test_officer_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.post(
            f"/api/v1/incidents/{incident.id}/updates",
            json={"content": "Fire contained and cleared", "status_changed_to": "resolved"},
        )
        assert resp.status_code == 201
        assert incident.status == "resolved"
        assert incident.resolved_at is not None
    finally:
        app.dependency_overrides.clear()
