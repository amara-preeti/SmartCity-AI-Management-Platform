"""Async HTTP client for communicating with the SmartCity AI Services microservice."""
from __future__ import annotations

import logging
import os
from typing import Any, Dict, Optional
import httpx

logger = logging.getLogger(__name__)


class AIClient:
    """Resilient wrapper around ai-services endpoints with graceful fallback."""

    def __init__(
        self,
        base_url: Optional[str] = None,
        api_key: Optional[str] = None,
        timeout: float = 3.0,
    ):
        self.base_url = (base_url or os.getenv("AI_SERVICE_URL", "http://ai-services:8001")).rstrip("/")
        self.api_key = api_key if api_key is not None else os.getenv("AI_SERVICE_API_KEY", "")
        self.timeout = timeout

    def _headers(self) -> Dict[str, str]:
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["X-API-Key"] = self.api_key
        return headers

    async def classify_complaint(self, text: str) -> Optional[Dict[str, Any]]:
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                resp = await client.post(
                    f"{self.base_url}/predict/classify-complaint",
                    json={"complaint_text": text},
                    headers=self._headers(),
                )
                if resp.status_code == 200:
                    return resp.json()
        except Exception as exc:
            logger.warning("AI complaint classification unavailable: %s", exc)
        return None
