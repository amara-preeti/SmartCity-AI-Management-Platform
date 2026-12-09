"""Tests for audit logging on admin user modifications."""
import uuid
import pytest
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app
from app.models.infrastructure import AuditLog


@pytest.mark.asyncio
async def test_admin_user_update_records_audit_log(async_client: AsyncClient, test_admin_user, mock_db_session):
    target = SimpleNamespace(
        id=uuid.uuid4(),
        email="u@smartcity.gov",
        full_name="Citizen",
        role="citizen",
        phone=None,
        is_active=True,
        is_verified=True,
        department_id=None,
        last_login=None,
        created_at=datetime.now(timezone.utc),
    )
    res_mock = MagicMock()
    res_mock.scalar_one_or_none.return_value = target
    mock_db_session.execute = AsyncMock(return_value=res_mock)
    mock_db_session.refresh = AsyncMock()

    app.dependency_overrides[get_current_user] = lambda: test_admin_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.patch(f"/api/v1/users/{target.id}", json={"role": "officer"})
        assert resp.status_code == 200
        assert mock_db_session.add.called
        added_obj = mock_db_session.add.call_args[0][0]
        assert isinstance(added_obj, AuditLog)
        assert added_obj.action == "UPDATE_USER"
        assert added_obj.changes == {"role": "officer"}
    finally:
        app.dependency_overrides.clear()
