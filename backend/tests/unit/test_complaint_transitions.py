"""Tests for complaint lifecycle state-machine transitions."""
import uuid
import pytest
from types import SimpleNamespace
from datetime import datetime, timezone
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_officer_cannot_reopen_closed_complaint(async_client: AsyncClient, test_officer_user, mock_db_session):
    now = datetime.now(timezone.utc)
    comp = SimpleNamespace(
        id=uuid.uuid4(),
        reference_number="CMP-2026-99999",
        title="Fixed pothole",
        description="Repaired last week",
        category="road_infrastructure",
        status="closed",
        priority="low",
        address=None,
        latitude=None,
        longitude=None,
        ward=None,
        rating=5,
        citizen_id=uuid.uuid4(),
        assigned_officer_id=test_officer_user.id,
        department_id=None,
        created_at=now,
        updated_at=now,
    )
    res_mock = MagicMock()
    res_mock.scalar_one_or_none.return_value = comp
    mock_db_session.execute = AsyncMock(return_value=res_mock)

    app.dependency_overrides[get_current_user] = lambda: test_officer_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.patch(
            f"/api/v1/complaints/{comp.id}",
            json={"status": "in_progress"},
        )
        assert resp.status_code == 409
    finally:
        app.dependency_overrides.clear()
