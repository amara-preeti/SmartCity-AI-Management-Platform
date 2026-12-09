"""Secure file upload validation and path-traversal-safe naming utilities."""
from __future__ import annotations

import uuid
from pathlib import Path
from typing import Iterable, Tuple
from fastapi import HTTPException

from app.core.config import settings


def validate_upload(
    filename: str,
    content: bytes,
    allowed_extensions: Iterable[str] = settings.ALLOWED_UPLOAD_EXTENSIONS,
    max_size_mb: int = settings.MAX_UPLOAD_SIZE_MB,
) -> Tuple[str, str]:
    """Validate upload extension and size, returning (safe_storage_name, sanitized_original)."""
    clean_name = Path(filename or "upload").name
    ext = Path(clean_name).suffix.lower()
    allowed = {e.lower() for e in allowed_extensions}
    if not ext or ext not in allowed:
        raise HTTPException(status_code=400, detail=f"Unsupported file extension: {ext or 'none'}")

    max_bytes = max_size_mb * 1024 * 1024
    if len(content) == 0:
        raise HTTPException(status_code=400, detail="Uploaded file is empty")
    if len(content) > max_bytes:
        raise HTTPException(status_code=413, detail=f"File exceeds {max_size_mb} MB limit")

    storage_name = f"{uuid.uuid4().hex}{ext}"
    return storage_name, clean_name
