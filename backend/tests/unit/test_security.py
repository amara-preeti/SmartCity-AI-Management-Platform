"""Unit tests for security utilities (hashing, JWT tokens)."""
import pytest
from datetime import timedelta
from app.core.security import (
    get_password_hash,
    verify_password,
    create_access_token,
    create_refresh_token,
    create_password_reset_token,
    verify_token,
    decode_token,
)


def test_password_hashing():
    raw_password = "SecurePassword@123"
    hashed = get_password_hash(raw_password)
    assert hashed != raw_password
    assert verify_password(raw_password, hashed) is True
    assert verify_password("WrongPassword@123", hashed) is False
    assert verify_password("WrongPassword@123", "not-a-valid-hash") is False


def test_access_token_creation_and_verification():
    subject = "user-12345"
    token = create_access_token(subject=subject, expires_delta=timedelta(minutes=15))
    assert isinstance(token, str)
    
    verified_sub = verify_token(token, token_type="access")
    assert verified_sub == subject

    # Token decoded should have expected fields
    payload = decode_token(token)
    assert payload["sub"] == subject
    assert payload["type"] == "access"
    assert "exp" in payload


def test_refresh_token_creation():
    subject = "user-67890"
    token = create_refresh_token(subject=subject)
    assert isinstance(token, str)
    
    verified_sub = verify_token(token, token_type="refresh")
    assert verified_sub == subject

    # Should fail if verifying as access token
    assert verify_token(token, token_type="access") is None


def test_password_reset_token():
    email = "citizen@smartcity.gov"
    token = create_password_reset_token(email=email)
    assert isinstance(token, str)
    
    verified_email = verify_token(token, token_type="password_reset")
    assert verified_email == email
