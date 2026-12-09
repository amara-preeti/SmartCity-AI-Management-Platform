"""Notification creation helper service."""
from __future__ import annotations

from typing import Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.infrastructure import Notification


def notify_user(
    db: AsyncSession,
    user_id: UUID,
    title: str,
    message: str,
    notification_type: str = "info",
    related_resource: Optional[str] = None,
    related_resource_id: Optional[str] = None,
) -> Notification:
    """Create a persistent Notification record in the current DB session."""
    notif = Notification(
        user_id=user_id,
        title=title,
        message=message,
        notification_type=notification_type,
        related_resource=related_resource,
        related_resource_id=related_resource_id,
    )
    db.add(notif)
    return notif
