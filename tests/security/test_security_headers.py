"""Security regression tests verifying headers, CORS, and SQL LIKE escaping."""
import os
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[2] / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

os.environ.setdefault("DATABASE_URL", "sqlite+aiosqlite:///:memory:")
os.environ.setdefault("DEBUG", "false")
os.environ.setdefault("SECRET_KEY", "test-security-suite-secret-key-32-characters")

from fastapi.testclient import TestClient  # noqa: E402
from app.core.config import settings  # noqa: E402
from app.main import app  # noqa: E402
from app.utils.sql import escape_like  # noqa: E402


def test_security_headers_and_cors_allowlists():
    client = TestClient(app)
    res = client.get("/api/v1/health")
    assert res.status_code == 200
    assert res.headers.get("x-content-type-options") == "nosniff"
    assert res.headers.get("x-frame-options") == "DENY"
    assert "*" not in settings.CORS_ALLOW_METHODS
    assert "*" not in settings.CORS_ALLOW_HEADERS


def test_sql_like_escaping_blocks_wildcards():
    assert escape_like("%admin_100%") == "\\%admin\\_100\\%"
