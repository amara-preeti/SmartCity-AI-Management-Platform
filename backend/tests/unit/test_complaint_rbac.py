"""Security tests for complaint update role-based access control."""
import uuid
import pytest
from types import SimpleNamespace
from datetime import datetime, timezone
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


def _make_complaint(citizen_id: uuid.UUID):
    now = datetime.now(timezone.utc)
    return SimpleNamespace(
        id=uuid.uuid4(),
        reference_number="CMP-2026-12345",
        title="Broken streetlight",
        description="Dark street corner",
        category="electricity",
        status="submitted",
        priority="medium",
        address=None,
        latitude=None,
        longitude=None,
        ward=None,
        rating=None,
        citizen_id=citizen_id,
        assigned_officer_id=None,
        department_id=None,
        created_at=now,
        updated_at=now,
    )


@pytest.mark.asyncio
async def test_citizen_cannot_escalate_complaint_status(async_client: AsyncClient, test_citizen_user, mock_db_session):
    comp = _make_complaint(test_citizen_user.id)
    res_mock = MagicMock()
    res_mock.scalar_one_or_none.return_value = comp
    mock_db_session.execute = AsyncMock(return_value=res_mock)

    app.dependency_overrides[get_current_user] = lambda: test_citizen_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.patch(
            f"/api/v1/complaints/{comp.id}",
            json={"status": "resolved"},
        )
        assert resp.status_code == 403
        assert comp.status == "submitted"
    finally:
        app.dependency_overrides.clear()


@pytest.mark.asyncio
async def test_officer_can_update_complaint_status(async_client: AsyncClient, test_officer_user, test_citizen_user, mock_db_session):
    comp = _make_complaint(test_citizen_user.id)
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
        assert resp.json()["status"] == "in_progress"
    finally:
        app.dependency_overrides.clear()
