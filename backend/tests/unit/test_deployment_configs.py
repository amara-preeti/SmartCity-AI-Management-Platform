"""Tests for Docker Compose asyncpg URL and Alembic credential hygiene."""
from pathlib import Path


def test_docker_compose_and_alembic_configs():
    root = Path(__file__).resolve().parents[3]
    dc = (root / "docker-compose.yml").read_text(encoding="utf-8")
    assert "postgresql+asyncpg://" in dc
    assert "VITE_API_URL=" in dc

    alembic_ini = (root / "backend" / "alembic.ini").read_text(encoding="utf-8")
    assert "smartcity_pass" not in alembic_ini
