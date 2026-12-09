"""Tests for admin user update payload validation."""
import uuid
import pytest
from types import SimpleNamespace
from datetime import datetime, timezone
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_update_user_rejects_invalid_role_and_bad_uuid(async_client: AsyncClient, test_admin_user, mock_db_session):
    app.dependency_overrides[get_current_user] = lambda: test_admin_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        uid = uuid.uuid4()
        r1 = await async_client.patch(f"/api/v1/users/{uid}", json={"role": "root_god"})
        assert r1.status_code == 422

        r2 = await async_client.patch(f"/api/v1/users/{uid}", json={"department_id": "not-a-uuid"})
        assert r2.status_code == 422
    finally:
        app.dependency_overrides.clear()


@pytest.mark.asyncio
async def test_update_user_accepts_valid_role_and_department_uuid(async_client: AsyncClient, test_admin_user, mock_db_session):
    now = datetime.now(timezone.utc)
    target_user = SimpleNamespace(
        id=uuid.uuid4(),
        email="target@smartcity.gov",
        full_name="Target User",
        role="citizen",
        phone=None,
        is_active=True,
        is_verified=True,
        department_id=None,
        last_login=None,
        created_at=now,
    )
    res_mock = MagicMock()
    res_mock.scalar_one_or_none.return_value = target_user
    mock_db_session.execute = AsyncMock(return_value=res_mock)
    mock_db_session.refresh = AsyncMock()

    app.dependency_overrides[get_current_user] = lambda: test_admin_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        dept_id = uuid.uuid4()
        resp = await async_client.patch(
            f"/api/v1/users/{target_user.id}",
            json={"role": "officer", "department_id": str(dept_id)},
        )
        assert resp.status_code == 200
        assert resp.json()["role"] == "officer"
        assert resp.json()["department_id"] == str(dept_id)
    finally:
        app.dependency_overrides.clear()
