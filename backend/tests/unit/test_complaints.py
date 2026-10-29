"""Unit tests for complaint system endpoints."""
import pytest
import uuid
from httpx import AsyncClient
from unittest.mock import AsyncMock, MagicMock
from app.core.deps import get_db, get_current_user
from app.main import app
from app.models.user import User


@pytest.mark.asyncio
async def test_create_complaint_requires_auth(async_client: AsyncClient):
    payload = {
        "title": "Broken water pipeline",
        "description": "Clean water flooding the street for the past 4 hours",
        "category": "water_supply",
        "priority": "high"
    }
    response = await async_client.post("/api/v1/complaints", json=payload)
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_create_complaint_authenticated(async_client: AsyncClient, test_citizen_user: User, mock_db_session):
    mock_db_session.refresh = AsyncMock()
    app.dependency_overrides[get_current_user] = lambda: test_citizen_user
    app.dependency_overrides[get_db] = lambda: mock_db_session

    try:
        payload = {
            "title": "Broken street light near junction",
            "description": "Street light has not been operational for over a week",
            "category": "electricity",
            "priority": "medium",
            "latitude": 12.9716,
            "longitude": 77.5946
        }
        headers = {"Authorization": "Bearer fake_token"}
        response = await async_client.post("/api/v1/complaints", json=payload, headers=headers)
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == payload["title"]
        assert data["category"] == "electricity"
        assert "reference_number" in data
    finally:
        app.dependency_overrides.pop(get_current_user, None)
        app.dependency_overrides.pop(get_db, None)
