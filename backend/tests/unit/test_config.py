"""Unit tests for configuration settings."""
from app.core.config import settings


def test_app_settings():
    assert settings.PROJECT_NAME == "SmartCity AI Management Platform"
    assert settings.API_V1_STR == "/api/v1"
    assert settings.ALGORITHM == "HS256"
    assert settings.ACCESS_TOKEN_EXPIRE_MINUTES > 0
    assert settings.REFRESH_TOKEN_EXPIRE_DAYS > 0
    assert len(settings.SECRET_KEY) >= 32
