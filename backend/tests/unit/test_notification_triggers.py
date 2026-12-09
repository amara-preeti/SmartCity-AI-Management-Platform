"""Tests for automatic notification creation on complaint status updates."""
import uuid
import pytest
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app
from app.models.infrastructure import Notification


@pytest.mark.asyncio
async def test_status_update_creates_citizen_notification(async_client: AsyncClient, test_officer_user, test_citizen_user, mock_db_session):
    now = datetime.now(timezone.utc)
    comp = SimpleNamespace(
        id=uuid.uuid4(),
        reference_number="CMP-2026-11111",
        title="Road issue",
        description="Needs patching",
        category="road_infrastructure",
        status="submitted",
        priority="medium",
        address=None,
        latitude=None,
        longitude=None,
        ward=None,
        rating=None,
        citizen_id=test_citizen_user.id,
        assigned_officer_id=None,
        department_id=None,
        created_at=now,
        updated_at=now,
    )
    res_mock = MagicMock()
    res_mock.scalar_one_or_none.return_value = comp
    mock_db_session.execute = AsyncMock(return_value=res_mock)
    mock_db_session.refresh = AsyncMock()

    app.dependency_overrides[get_current_user] = lambda: test_officer_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.patch(
            f"/api/v1/complaints/{comp.id}",
            json={"status": "in_progress"},
        )
        assert resp.status_code == 200
        assert mock_db_session.add.called
        notif = mock_db_session.add.call_args[0][0]
        assert isinstance(notif, Notification)
        assert notif.user_id == test_citizen_user.id
        assert "in_progress" in notif.message
    finally:
        app.dependency_overrides.clear()
