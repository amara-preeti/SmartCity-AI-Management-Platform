"""Audit logging service helper."""
from __future__ import annotations

from typing import Any, Dict, Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.infrastructure import AuditLog


def record_audit_event(
    db: AsyncSession,
    action: str,
    resource: str,
    user_id: Optional[UUID] = None,
    resource_id: Optional[str] = None,
    changes: Optional[Dict[str, Any]] = None,
    ip_address: Optional[str] = None,
) -> AuditLog:
    """Attach an AuditLog entry to the active SQLAlchemy session."""
    entry = AuditLog(
        user_id=user_id,
        action=action,
        resource=resource,
        resource_id=resource_id,
        changes=changes,
        ip_address=ip_address,
    )
    db.add(entry)
    return entry
