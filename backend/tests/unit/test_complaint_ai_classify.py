"""Tests for AI auto-classification enrichment on POST /api/v1/complaints."""
import pytest
from unittest.mock import AsyncMock, patch
from httpx import AsyncClient

from app.core.deps import get_db, get_current_user
from app.main import app


@pytest.mark.asyncio
async def test_create_complaint_stores_ai_suggestion(async_client: AsyncClient, test_citizen_user, mock_db_session):
    mock_db_session.refresh = AsyncMock()
    app.dependency_overrides[get_current_user] = lambda: test_citizen_user
    app.dependency_overrides[get_db] = lambda: mock_db_session
    try:
        with patch(
            "app.api.routes.complaints.AIClient.classify_complaint",
            new=AsyncMock(return_value={"category": "water_supply", "confidence": 0.94}),
        ):
            resp = await async_client.post(
                "/api/v1/complaints",
                json={
                    "title": "Water main leak",
                    "description": "Large pipe burst flooding main avenue",
                    "category": "water_supply",
                },
            )
        assert resp.status_code == 201
        data = resp.json()
        assert data["ai_suggested_category"] == "water_supply"
        assert data["ai_confidence"] == 0.94
    finally:
        app.dependency_overrides.clear()
