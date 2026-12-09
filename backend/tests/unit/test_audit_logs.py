"""Tests for admin /api/v1/audit-logs endpoint."""
import uuid
import pytest
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_audit_logs_admin_only_and_paginated(async_client: AsyncClient, test_citizen_user, test_admin_user, mock_db_session):
    app.dependency_overrides[get_current_user] = lambda: test_citizen_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        denied = await async_client.get("/api/v1/audit-logs")
        assert denied.status_code == 403
    finally:
        app.dependency_overrides.clear()

    entry = SimpleNamespace(
        id=uuid.uuid4(),
        user_id=test_admin_user.id,
        action="UPDATE_ROLE",
        resource="user",
        resource_id=str(uuid.uuid4()),
        changes={"role": "officer"},
        ip_address="127.0.0.1",
        created_at=datetime.now(timezone.utc),
    )
    count_mock = MagicMock()
    count_mock.scalar_one.return_value = 1
    items_mock = MagicMock()
    items_mock.scalars.return_value.all.return_value = [entry]
    mock_db_session.execute = AsyncMock(side_effect=[count_mock, items_mock])

    app.dependency_overrides[get_current_user] = lambda: test_admin_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.get("/api/v1/audit-logs", params={"action": "UPDATE_ROLE"})
        assert resp.status_code == 200
        body = resp.json()
        assert body["total"] == 1
        assert body["items"][0]["action"] == "UPDATE_ROLE"
    finally:
        app.dependency_overrides.clear()
