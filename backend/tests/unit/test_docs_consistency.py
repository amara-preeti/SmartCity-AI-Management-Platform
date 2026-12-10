"""Tests ensuring example.env aligns with backend and frontend settings."""
from pathlib import Path


def test_example_env_has_asyncpg_and_vite_api_url():
    root = Path(__file__).resolve().parents[3]
    env_text = (root / "example.env").read_text(encoding="utf-8")
    assert "postgresql+asyncpg://" in env_text
    assert "VITE_API_URL=" in env_text
    assert "AI_SERVICE_URL=" in env_text
