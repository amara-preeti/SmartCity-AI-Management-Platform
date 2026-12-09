"""Tests for backend AIClient HTTP wrapper and fallback behavior."""
import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from app.services.ai_client import AIClient


@pytest.mark.asyncio
async def test_ai_client_returns_classification_and_handles_outage():
    client = AIClient(base_url="http://ai-test:8001", api_key="secret-key")
    assert client._headers()["X-API-Key"] == "secret-key"

    mock_resp = MagicMock(status_code=200)
    mock_resp.json.return_value = {"category": "water_supply", "confidence": 0.91}

    with patch("httpx.AsyncClient.post", new=AsyncMock(return_value=mock_resp)):
        res = await client.classify_complaint("Water pipe burst")
        assert res == {"category": "water_supply", "confidence": 0.91}

    with patch("httpx.AsyncClient.post", new=AsyncMock(side_effect=RuntimeError("timeout"))):
        fallback = await client.classify_complaint("Water pipe burst")
        assert fallback is None
