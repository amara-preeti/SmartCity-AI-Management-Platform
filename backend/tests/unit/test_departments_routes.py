"""Tests for dedicated /api/v1/departments CRUD routes."""
import uuid
import pytest
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_create_department_requires_admin(async_client: AsyncClient, test_citizen_user, mock_db_session):
    app.dependency_overrides[get_current_user] = lambda: test_citizen_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.post("/api/v1/departments", json={"name": "Water", "code": "WAT"})
        assert resp.status_code == 403
    finally:
        app.dependency_overrides.clear()


@pytest.mark.asyncio
async def test_list_and_update_department(async_client: AsyncClient, test_admin_user, mock_db_session):
    dept = SimpleNamespace(
        id=uuid.uuid4(),
        name="Water Works",
        code="WAT",
        description=None,
        head_name=None,
        email=None,
        phone=None,
        is_active=True,
    )
    list_mock = MagicMock()
    list_mock.scalars.return_value.all.return_value = [dept]
    one_mock = MagicMock()
    one_mock.scalar_one_or_none.return_value = dept
    mock_db_session.execute = AsyncMock(side_effect=[list_mock, one_mock])
    mock_db_session.refresh = AsyncMock()

    app.dependency_overrides[get_current_user] = lambda: test_admin_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        r_list = await async_client.get("/api/v1/departments")
        assert r_list.status_code == 200
        assert r_list.json()[0]["code"] == "WAT"

        r_patch = await async_client.patch(
            f"/api/v1/departments/{dept.id}",
            json={"head_name": "Chief Engineer"},
        )
        assert r_patch.status_code == 200
        assert r_patch.json()["head_name"] == "Chief Engineer"
    finally:
        app.dependency_overrides.clear()
