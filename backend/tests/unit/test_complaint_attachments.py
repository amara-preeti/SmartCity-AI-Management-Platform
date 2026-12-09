"""Tests for complaint attachment upload and ownership RBAC."""
import uuid
import pytest
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_upload_attachment_validates_ownership_and_type(async_client: AsyncClient, test_citizen_user, mock_db_session):
    other_comp = SimpleNamespace(id=uuid.uuid4(), citizen_id=uuid.uuid4())
    res_mock = MagicMock()
    res_mock.scalar_one_or_none.return_value = other_comp
    mock_db_session.execute = AsyncMock(return_value=res_mock)

    app.dependency_overrides[get_current_user] = lambda: test_citizen_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        denied = await async_client.post(
            f"/api/v1/complaints/{other_comp.id}/attachments",
            files={"file": ("photo.jpg", b"jpegdata", "image/jpeg")},
        )
        assert denied.status_code == 403

        own_comp = SimpleNamespace(id=uuid.uuid4(), citizen_id=test_citizen_user.id)
        res_mock.scalar_one_or_none.return_value = own_comp
        mock_db_session.refresh = AsyncMock()
        ok = await async_client.post(
            f"/api/v1/complaints/{own_comp.id}/attachments",
            files={"file": ("photo.jpg", b"jpegdata", "image/jpeg")},
        )
        assert ok.status_code == 201
        assert ok.json()["file_name"] == "photo.jpg"
    finally:
        app.dependency_overrides.clear()
