"""Tests for SQL LIKE wildcard escaping helper."""
from app.utils.sql import escape_like


def test_escape_like_escapes_wildcards_and_backslash():
    assert escape_like("100%_test\\path") == "100\\%\\_test\\\\path"
    assert escape_like("normal query") == "normal query"
