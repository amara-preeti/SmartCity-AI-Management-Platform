"""User management routes (admin only for sensitive ops)."""
from __future__ import annotations

from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, EmailStr, field_validator
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import get_current_user, require_admin
from app.core.security import get_password_hash
from app.models.user import User, Department
from app.services.audit_service import record_audit_event
from app.utils.sql import escape_like

router = APIRouter()


ALLOWED_USER_ROLES = {"citizen", "officer", "admin", "super_admin", "emergency"}


class UserUpdateAdmin(BaseModel):
    full_name: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None
    department_id: Optional[UUID] = None
    phone: Optional[str] = None

    @field_validator("role")
    @classmethod
    def validate_role(cls, value: Optional[str]) -> Optional[str]:
        if value is not None and value not in ALLOWED_USER_ROLES:
            raise ValueError(f"role must be one of {sorted(ALLOWED_USER_ROLES)}")
        return value


def _serialize_user(u: User) -> dict:
    return {
        "id": str(u.id),
        "email": u.email,
        "full_name": u.full_name,
        "role": u.role,
        "phone": u.phone,
        "is_active": u.is_active,
        "is_verified": u.is_verified,
        "department_id": str(u.department_id) if u.department_id else None,
        "last_login": u.last_login.isoformat() if u.last_login else None,
        "created_at": u.created_at.isoformat() if u.created_at else None,
    }


@router.get("")
async def list_users(
    role: Optional[str] = None,
    search: Optional[str] = None,
    is_active: Optional[bool] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    _admin=Depends(require_admin),
):
    """List all users (admin only)."""
    query = select(User)
    if role:
        query = query.where(User.role == role)
    if is_active is not None:
        query = query.where(User.is_active == is_active)
    if search:
        safe_search = escape_like(search)
        query = query.where(
            User.email.ilike(f"%{safe_search}%", escape="\\")
            | User.full_name.ilike(f"%{safe_search}%", escape="\\")
        )

    total = (await db.execute(select(func.count()).select_from(query.subquery()))).scalar_one()
    query = query.order_by(User.created_at.desc()).offset((page - 1) * page_size).limit(page_size)
    users = (await db.execute(query)).scalars().all()

    return {"items": [_serialize_user(u) for u in users], "total": total, "page": page, "page_size": page_size}


@router.get("/{user_id}")
async def get_user(user_id: UUID, db: AsyncSession = Depends(get_db), _admin=Depends(require_admin)):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return _serialize_user(user)


@router.patch("/{user_id}")
async def update_user(
    user_id: UUID,
    payload: UserUpdateAdmin,
    db: AsyncSession = Depends(get_db),
    _admin=Depends(require_admin),
):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    data = payload.model_dump(exclude_none=True)
    for field, value in data.items():
        setattr(user, field, value)
    serializable_changes = {
        k: str(v) if isinstance(v, UUID) else v for k, v in data.items()
    }
    record_audit_event(
        db=db,
        action="UPDATE_USER",
        resource="user",
        user_id=_admin.id,
        resource_id=str(user.id),
        changes=serializable_changes,
    )
    await db.commit()
    await db.refresh(user)
    return _serialize_user(user)


@router.delete("/{user_id}", status_code=204)
async def deactivate_user(user_id: UUID, db: AsyncSession = Depends(get_db), _admin=Depends(require_admin)):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.is_active = False
    await db.commit()


# ─── Department Routes ────────────────────────────────────────────────────────

@router.get("/departments/", tags=["departments"])
async def list_departments(db: AsyncSession = Depends(get_db), _=Depends(get_current_user)):
    depts = (await db.execute(select(Department).where(Department.is_active == True))).scalars().all()
    return [
        {"id": str(d.id), "name": d.name, "code": d.code, "email": d.email, "phone": d.phone}
        for d in depts
    ]
