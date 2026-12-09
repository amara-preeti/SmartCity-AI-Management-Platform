"""Pytest fixtures for backend unit and integration tests."""
import asyncio
import os
import uuid
import pytest
import pytest_asyncio
from typing import AsyncGenerator
from unittest.mock import MagicMock, AsyncMock

# Set testing environment variables
os.environ["APP_ENV"] = "testing"
os.environ["SECRET_KEY"] = "test-secret-key-for-testing-purposes-only-32chars"
os.environ["JWT_SECRET_KEY"] = "test-jwt-secret-key-for-testing-purposes-32chars"
os.environ.setdefault("DATABASE_URL", "sqlite+aiosqlite:///:memory:")
os.environ.setdefault("DEBUG", "false")

from httpx import AsyncClient, ASGITransport
from app.main import app
from app.core.security import create_access_token, get_password_hash
from app.core.deps import get_db, get_current_user
from app.models.user import User, Department


@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for each test case."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def mock_db_session():
    """Create a mock database session."""
    session = AsyncMock()
    session.execute = AsyncMock()
    session.commit = AsyncMock()
    session.rollback = AsyncMock()
    session.flush = AsyncMock()
    session.add = MagicMock()
    session.add_all = MagicMock()
    session.delete = MagicMock()
    return session


@pytest.fixture
def test_admin_user() -> User:
    """Create a mock admin user."""
    return User(
        id=uuid.uuid4(),
        email="admin@test.gov",
        full_name="Admin User",
        role="admin",
        hashed_password=get_password_hash("AdminPass123"),
        is_active=True,
        is_verified=True,
    )


@pytest.fixture
def test_officer_user() -> User:
    """Create a mock officer user."""
    return User(
        id=uuid.uuid4(),
        email="officer@test.gov",
        full_name="Officer User",
        role="officer",
        hashed_password=get_password_hash("OfficerPass123"),
        is_active=True,
        is_verified=True,
    )


@pytest.fixture
def test_citizen_user() -> User:
    """Create a mock citizen user."""
    return User(
        id=uuid.uuid4(),
        email="citizen@test.com",
        full_name="Citizen User",
        role="citizen",
        hashed_password=get_password_hash("CitizenPass123"),
        is_active=True,
        is_verified=True,
    )


@pytest.fixture
def admin_token(test_admin_user: User) -> str:
    """Generate access token for admin."""
    return create_access_token(subject=str(test_admin_user.id))


@pytest.fixture
def citizen_token(test_citizen_user: User) -> str:
    """Generate access token for citizen."""
    return create_access_token(subject=str(test_citizen_user.id))


@pytest_asyncio.fixture
async def async_client() -> AsyncGenerator[AsyncClient, None]:
    """Async test client for FastAPI application."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client
