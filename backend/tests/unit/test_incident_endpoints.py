"""Tests for PATCH /incidents/{id} and GET /incidents/{id}/updates."""
import uuid
import pytest
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_patch_incident_and_list_updates(async_client: AsyncClient, test_officer_user, mock_db_session):
    inc = SimpleNamespace(id=uuid.uuid4(), status="reported", severity="medium", resolved_at=None)
    res_mock = MagicMock()
    res_mock.scalar_one_or_none.return_value = inc
    upd_mock = MagicMock()
    upd_mock.scalars.return_value.all.return_value = [
        SimpleNamespace(
            id=uuid.uuid4(),
            incident_id=inc.id,
            user_id=test_officer_user.id,
            content="Unit dispatched",
            status_changed_to="responding",
            created_at=datetime.now(timezone.utc),
        )
    ]
    mock_db_session.execute = AsyncMock(side_effect=[res_mock, upd_mock])

    app.dependency_overrides[get_current_user] = lambda: test_officer_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        patch_resp = await async_client.patch(
            f"/api/v1/incidents/{inc.id}",
            json={"status": "resolved", "severity": "high"},
        )
        assert patch_resp.status_code == 200
        assert patch_resp.json()["status"] == "resolved"
        assert patch_resp.json()["resolved_at"] is not None

        list_resp = await async_client.get(f"/api/v1/incidents/{inc.id}/updates")
        assert list_resp.status_code == 200
        assert len(list_resp.json()) == 1
    finally:
        app.dependency_overrides.clear()
