"""Tests for duplicate waste bin conflict detection and collection notes."""
import uuid
import pytest
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_create_duplicate_bin_returns_409(async_client: AsyncClient, test_officer_user, mock_db_session):
    res_mock = MagicMock()
    res_mock.scalar_one_or_none.return_value = SimpleNamespace(id=uuid.uuid4(), bin_code="BIN-001")
    mock_db_session.execute = AsyncMock(return_value=res_mock)

    app.dependency_overrides[get_current_user] = lambda: test_officer_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        resp = await async_client.post(
            "/api/v1/waste/bins",
            json={"bin_code": "BIN-001", "address": "Main Plaza", "latitude": 17.38, "longitude": 78.48},
        )
        assert resp.status_code == 409
    finally:
        app.dependency_overrides.clear()
