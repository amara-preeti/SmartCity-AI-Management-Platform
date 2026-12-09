"""Complaint management routes — full CRUD + comments + status updates."""
from __future__ import annotations

import secrets
import string
from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile, status
from pydantic import BaseModel, Field
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.database import get_db
from app.core.deps import get_current_user, require_officer
from app.models.complaint import Complaint, ComplaintAttachment, ComplaintComment
from app.utils.uploads import validate_upload
from app.models.user import User
from app.services.ai_client import AIClient
from app.services.notification_service import notify_user
from app.utils.sql import escape_like

router = APIRouter()


# ─── Schemas ──────────────────────────────────────────────────────────────────

class ComplaintCreate(BaseModel):
    title: str = Field(..., min_length=5, max_length=300)
    description: str = Field(..., min_length=10)
    category: str
    priority: str = "medium"
    address: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    ward: Optional[str] = None


class ComplaintUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    assigned_officer_id: Optional[str] = None
    department_id: Optional[str] = None


class CommentCreate(BaseModel):
    content: str = Field(..., min_length=1)
    is_internal: bool = False


class RatingCreate(BaseModel):
    rating: int = Field(..., ge=1, le=5)
    rating_comment: Optional[str] = None


def _generate_reference() -> str:
    """Generate a cryptographically random complaint reference number."""
    alphabet = string.ascii_uppercase + string.digits
    suffix = "".join(secrets.choice(alphabet) for _ in range(8))
    import datetime
    return f"CMP-{datetime.date.today().year}-{suffix}"


def _serialize_complaint(c: Complaint) -> dict:
    return {
        "id": str(c.id),
        "reference_number": c.reference_number,
        "title": c.title,
        "description": c.description,
        "category": c.category,
        "status": c.status,
        "priority": c.priority,
        "address": c.address,
        "latitude": c.latitude,
        "longitude": c.longitude,
        "ward": c.ward,
        "ai_suggested_category": getattr(c, "ai_suggested_category", None),
        "ai_confidence": getattr(c, "ai_confidence", None),
        "rating": c.rating,
        "citizen_id": str(c.citizen_id),
        "assigned_officer_id": str(c.assigned_officer_id) if c.assigned_officer_id else None,
        "department_id": str(c.department_id) if c.department_id else None,
        "created_at": c.created_at.isoformat() if c.created_at else None,
        "updated_at": c.updated_at.isoformat() if c.updated_at else None,
    }


# ─── Endpoints ────────────────────────────────────────────────────────────────

@router.post("", status_code=status.HTTP_201_CREATED)
async def create_complaint(
    payload: ComplaintCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Submit a new citizen complaint / service request."""
    ai_res = await AIClient().classify_complaint(f"{payload.title}. {payload.description}")
    complaint = Complaint(
        reference_number=_generate_reference(),
        title=payload.title,
        description=payload.description,
        category=payload.category,
        priority=payload.priority,
        address=payload.address,
        latitude=payload.latitude,
        longitude=payload.longitude,
        ward=payload.ward,
        ai_suggested_category=ai_res.get("category") if ai_res else None,
        ai_confidence=ai_res.get("confidence") if ai_res else None,
        citizen_id=current_user.id,
        status="submitted",
    )
    db.add(complaint)
    await db.commit()
    await db.refresh(complaint)
    return _serialize_complaint(complaint)


@router.get("")
async def list_complaints(
    status: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    priority: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """List complaints with filtering, search, and pagination."""
    query = select(Complaint)

    # Citizens only see their own complaints
    if current_user.role == "citizen":
        query = query.where(Complaint.citizen_id == current_user.id)
    # Officers see their department's complaints
    elif current_user.role == "officer" and current_user.department_id:
        query = query.where(Complaint.department_id == current_user.department_id)

    if status:
        query = query.where(Complaint.status == status)
    if category:
        query = query.where(Complaint.category == category)
    if priority:
        query = query.where(Complaint.priority == priority)
    if search:
        safe_search = escape_like(search)
        query = query.where(
            Complaint.title.ilike(f"%{safe_search}%", escape="\\")
            | Complaint.description.ilike(f"%{safe_search}%", escape="\\")
        )

    total_result = await db.execute(select(func.count()).select_from(query.subquery()))
    total = total_result.scalar_one()

    query = query.order_by(Complaint.created_at.desc())
    query = query.offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    complaints = result.scalars().all()

    return {
        "items": [_serialize_complaint(c) for c in complaints],
        "total": total,
        "page": page,
        "page_size": page_size,
        "pages": (total + page_size - 1) // page_size,
    }


@router.get("/{complaint_id}")
async def get_complaint(
    complaint_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get a single complaint by ID with comments."""
    result = await db.execute(
        select(Complaint)
        .where(Complaint.id == complaint_id)
        .options(selectinload(Complaint.comments))
    )
    complaint = result.scalar_one_or_none()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")

    # Access control
    if current_user.role == "citizen" and complaint.citizen_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    data = _serialize_complaint(complaint)
    data["comments"] = [
        {
            "id": str(c.id),
            "content": c.content,
            "is_internal": c.is_internal,
            "user_id": str(c.user_id),
            "status_changed_to": c.status_changed_to,
            "created_at": c.created_at.isoformat() if c.created_at else None,
        }
        for c in complaint.comments
        if not c.is_internal or current_user.role != "citizen"
    ]
    return data


@router.patch("/{complaint_id}")
async def update_complaint(
    complaint_id: UUID,
    payload: ComplaintUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Update complaint fields. Citizens can edit their own; officers can update status."""
    result = await db.execute(select(Complaint).where(Complaint.id == complaint_id))
    complaint = result.scalar_one_or_none()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")

    if current_user.role == "citizen" and complaint.citizen_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    update_data = payload.model_dump(exclude_none=True)
    if current_user.role == "citizen":
        disallowed = set(update_data.keys()) - {"title", "description"}
        if disallowed:
            raise HTTPException(
                status_code=403,
                detail="Citizens may only update complaint title or description",
            )

    valid_transitions = {
        "submitted": {"acknowledged", "in_progress", "rejected"},
        "acknowledged": {"in_progress", "resolved", "rejected"},
        "in_progress": {"resolved", "rejected"},
        "resolved": {"closed"},
        "closed": set(),
        "rejected": set(),
    }
    if "status" in update_data:
        new_status = update_data["status"]
        if new_status not in valid_transitions:
            raise HTTPException(status_code=422, detail="Invalid complaint status")
        if new_status != complaint.status and current_user.role not in {"admin", "super_admin"}:
            allowed_next = valid_transitions.get(complaint.status, set())
            if new_status not in allowed_next:
                raise HTTPException(
                    status_code=409,
                    detail=f"Cannot transition complaint from '{complaint.status}' to '{new_status}'",
                )

    old_status = complaint.status
    for field, value in update_data.items():
        setattr(complaint, field, value)

    if "status" in update_data and update_data["status"] != old_status:
        notify_user(
            db=db,
            user_id=complaint.citizen_id,
            title=f"Complaint {complaint.reference_number} updated",
            message=f"Status changed from {old_status} to {complaint.status}.",
            notification_type="status_update",
            related_resource="complaint",
            related_resource_id=str(complaint.id),
        )

    await db.commit()
    await db.refresh(complaint)
    return _serialize_complaint(complaint)


@router.post("/{complaint_id}/comments", status_code=201)
async def add_comment(
    complaint_id: UUID,
    payload: CommentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Add a comment to a complaint."""
    result = await db.execute(select(Complaint).where(Complaint.id == complaint_id))
    complaint = result.scalar_one_or_none()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")

    comment = ComplaintComment(
        complaint_id=complaint_id,
        user_id=current_user.id,
        content=payload.content,
        is_internal=payload.is_internal and current_user.role != "citizen",
    )
    db.add(comment)
    await db.commit()
    await db.refresh(comment)
    return {"id": str(comment.id), "content": comment.content, "created_at": comment.created_at.isoformat()}


@router.post("/{complaint_id}/rate")
async def rate_complaint(
    complaint_id: UUID,
    payload: RatingCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Rate a resolved complaint (citizens only)."""
    result = await db.execute(select(Complaint).where(Complaint.id == complaint_id))
    complaint = result.scalar_one_or_none()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    if complaint.citizen_id != current_user.id:
        raise HTTPException(status_code=403, detail="Can only rate your own complaints")
    if complaint.status not in ("resolved", "closed"):
        raise HTTPException(status_code=400, detail="Can only rate resolved complaints")

    complaint.rating = payload.rating
    complaint.rating_comment = payload.rating_comment
    await db.commit()
    return {"message": "Rating submitted", "rating": payload.rating}


@router.get("/{complaint_id}/attachments")
async def list_attachments(
    complaint_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """List attachments for a complaint (enforcing citizen ownership)."""
    comp_res = await db.execute(select(Complaint).where(Complaint.id == complaint_id))
    complaint = comp_res.scalar_one_or_none()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    if current_user.role == "citizen" and complaint.citizen_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    atts = (
        await db.execute(select(ComplaintAttachment).where(ComplaintAttachment.complaint_id == complaint_id))
    ).scalars().all()
    return [
        {
            "id": str(a.id),
            "file_name": a.file_name,
            "file_size": a.file_size,
            "mime_type": a.mime_type,
        }
        for a in atts
    ]


@router.post("/{complaint_id}/attachments", status_code=201)
async def upload_attachment(
    complaint_id: UUID,
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Upload a validated attachment for a complaint."""
    comp_res = await db.execute(select(Complaint).where(Complaint.id == complaint_id))
    complaint = comp_res.scalar_one_or_none()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    if current_user.role == "citizen" and complaint.citizen_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    content = await file.read()
    storage_name, clean_name = validate_upload(file.filename or "attachment", content)
    attachment = ComplaintAttachment(
        complaint_id=complaint_id,
        file_name=clean_name,
        file_path=f"uploads/{storage_name}",
        file_size=len(content),
        mime_type=file.content_type or "application/octet-stream",
        uploaded_by=current_user.id,
    )
    db.add(attachment)
    await db.commit()
    await db.refresh(attachment)
    return {"id": str(attachment.id), "file_name": attachment.file_name, "file_size": attachment.file_size}
