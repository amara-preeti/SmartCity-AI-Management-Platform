"""Tests for inactive user 403 handling and reference number generation."""
import uuid
import pytest
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
from fastapi import HTTPException

from app.core.deps import get_current_user
from app.core.security import create_access_token
from app.api.routes.complaints import _generate_reference
from app.api.routes._combined_routes import _incident_ref


@pytest.mark.asyncio
async def test_inactive_user_gets_403():
    uid = uuid.uuid4()
    token = create_access_token(str(uid))
    inactive_user = SimpleNamespace(id=uid, is_active=False, role="citizen")
    res_mock = MagicMock()
    res_mock.scalar_one_or_none.return_value = inactive_user
    db = MagicMock()
    db.execute = AsyncMock(return_value=res_mock)

    with pytest.raises(HTTPException) as exc_info:
        await get_current_user(token=token, db=db)
    assert exc_info.value.status_code == 403


def test_reference_generators_produce_unique_8char_suffixes():
    refs = {_generate_reference() for _ in range(100)}
    inc_refs = {_incident_ref() for _ in range(100)}
    assert len(refs) == 100
    assert len(inc_refs) == 100
    assert all(r.startswith("CMP-") and len(r.split("-")[-1]) == 8 for r in refs)
    assert all(r.startswith("INC-") and len(r.split("-")[-1]) == 8 for r in inc_refs)
