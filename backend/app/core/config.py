"""Application configuration using Pydantic Settings."""
from __future__ import annotations

import secrets
from functools import lru_cache
from typing import Any, List, Optional, Union

from pydantic import AnyHttpUrl, EmailStr, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central configuration loaded from environment variables or .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # ──────────────────────────────────────────────────────────────────
    # Project metadata
    # ──────────────────────────────────────────────────────────────────
    PROJECT_NAME: str = "SmartCity AI Management Platform"
    PROJECT_VERSION: str = "1.0.0"
    PROJECT_DESCRIPTION: str = (
        "AI-powered smart city management platform for urban infrastructure."
    )
    API_V1_STR: str = "/api/v1"
    ENVIRONMENT: str = "development"  # development | staging | production
    DEBUG: bool = True

    # ──────────────────────────────────────────────────────────────────
    # Security
    # ──────────────────────────────────────────────────────────────────
    SECRET_KEY: str = secrets.token_urlsafe(64)
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    PASSWORD_RESET_TOKEN_EXPIRE_HOURS: int = 1
    BCRYPT_ROUNDS: int = 12

    # ──────────────────────────────────────────────────────────────────
    # Database
    # ──────────────────────────────────────────────────────────────────
    DATABASE_URL: str = "postgresql+asyncpg://smartcity:smartcity@localhost:5432/smartcity"
    DATABASE_POOL_SIZE: int = 20
    DATABASE_MAX_OVERFLOW: int = 10
    DATABASE_POOL_TIMEOUT: int = 30
    DATABASE_ECHO: bool = False

    # ──────────────────────────────────────────────────────────────────
    # Redis
    # ──────────────────────────────────────────────────────────────────
    REDIS_URL: str = "redis://localhost:6379/0"
    REDIS_MAX_CONNECTIONS: int = 50
    CACHE_TTL_SECONDS: int = 300  # 5 minutes default

    # ──────────────────────────────────────────────────────────────────
    # CORS
    # ──────────────────────────────────────────────────────────────────
    CORS_ORIGINS: Union[List[AnyHttpUrl], List[str]] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
    ]
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: List[str] = ["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"]
    CORS_ALLOW_HEADERS: List[str] = ["Authorization", "Content-Type", "Accept", "Origin"]

    @field_validator("CORS_ORIGINS", mode="before")
    @classmethod
    def assemble_cors_origins(cls, v: Any) -> List[str]:
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",")]
        return v

    # ──────────────────────────────────────────────────────────────────
    # SMTP / Email
    # ──────────────────────────────────────────────────────────────────
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_TLS: bool = True
    SMTP_USER: Optional[str] = None
    SMTP_PASSWORD: Optional[str] = None
    EMAILS_FROM_EMAIL: Optional[EmailStr] = None
    EMAILS_FROM_NAME: Optional[str] = "SmartCity Platform"
    EMAILS_ENABLED: bool = False

    @model_validator(mode="after")
    def set_emails_enabled(self) -> "Settings":
        if self.SMTP_USER and self.SMTP_PASSWORD and self.EMAILS_FROM_EMAIL:
            self.EMAILS_ENABLED = True
        return self

    # ──────────────────────────────────────────────────────────────────
    # File uploads
    # ──────────────────────────────────────────────────────────────────
    UPLOAD_DIR: str = "uploads"
    MAX_UPLOAD_SIZE_MB: int = 10
    ALLOWED_UPLOAD_EXTENSIONS: List[str] = [
        ".jpg", ".jpeg", ".png", ".gif", ".pdf", ".csv", ".xlsx", ".doc", ".docx"
    ]

    # ──────────────────────────────────────────────────────────────────
    # Rate limiting
    # ──────────────────────────────────────────────────────────────────
    RATE_LIMIT_REQUESTS: int = 100
    RATE_LIMIT_WINDOW_SECONDS: int = 60
    AUTH_RATE_LIMIT_REQUESTS: int = 10
    AUTH_RATE_LIMIT_WINDOW_SECONDS: int = 300

    # ──────────────────────────────────────────────────────────────────
    # Pagination
    # ──────────────────────────────────────────────────────────────────
    DEFAULT_PAGE_SIZE: int = 20
    MAX_PAGE_SIZE: int = 100

    # ──────────────────────────────────────────────────────────────────
    # First superuser (bootstrapped on startup)
    # ──────────────────────────────────────────────────────────────────
    FIRST_SUPERUSER_EMAIL: str = "admin@smartcity.gov"
    FIRST_SUPERUSER_PASSWORD: str = "Admin@123456"
    FIRST_SUPERUSER_FULL_NAME: str = "System Administrator"

    # ──────────────────────────────────────────────────────────────────
    # Logging
    # ──────────────────────────────────────────────────────────────────
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "json"  # json | text

    # ──────────────────────────────────────────────────────────────────
    # External API keys (optional)
    # ──────────────────────────────────────────────────────────────────
    OPENWEATHER_API_KEY: Optional[str] = None
    GOOGLE_MAPS_API_KEY: Optional[str] = None

    @property
    def is_production(self) -> bool:
        return self.ENVIRONMENT == "production"

    @property
    def database_url_sync(self) -> str:
        """Synchronous database URL for Alembic."""
        return self.DATABASE_URL.replace("+asyncpg", "").replace("+aiosqlite", "")


@lru_cache()
def get_settings() -> Settings:
    """Return cached settings instance."""
    return Settings()


settings = get_settings()
