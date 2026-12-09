"""Tests for upload extension, size, and path-traversal sanitization."""
import pytest
from fastapi import HTTPException
from app.utils.uploads import validate_upload


def test_validate_upload_blocks_disallowed_and_sanitizes_paths():
    with pytest.raises(HTTPException) as exc1:
        validate_upload("../../evil.exe", b"mz")
    assert exc1.value.status_code == 400

    with pytest.raises(HTTPException) as exc2:
        validate_upload("empty.pdf", b"")
    assert exc2.value.status_code == 400

    storage_name, clean_name = validate_upload("../nested/photo.PNG", b"pngbytes")
    assert storage_name.endswith(".png")
    assert "/" not in storage_name and ".." not in storage_name
    assert clean_name == "photo.PNG"
