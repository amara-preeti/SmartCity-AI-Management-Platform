"""Department management routes (CRUD)."""
from __future__ import annotations

from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import get_current_user, require_admin
from app.models.user import Department

router = APIRouter()


class DepartmentCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)
    code: str = Field(..., min_length=2, max_length=20)
    description: Optional[str] = None
    head_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None


class DepartmentUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=150)
    description: Optional[str] = None
    head_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    is_active: Optional[bool] = None


def _serialize_dept(d: Department) -> dict:
    return {
        "id": str(d.id),
        "name": d.name,
        "code": d.code,
        "description": d.description,
        "head_name": d.head_name,
        "email": d.email,
        "phone": d.phone,
        "is_active": d.is_active,
    }


@router.get("")
async def list_departments(
    include_inactive: bool = False,
    db: AsyncSession = Depends(get_db),
    _=Depends(get_current_user),
):
    query = select(Department)
    if not include_inactive:
        query = query.where(Department.is_active == True)
    depts = (await db.execute(query.order_by(Department.name.asc()))).scalars().all()
    return [_serialize_dept(d) for d in depts]


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_department(
    payload: DepartmentCreate,
    db: AsyncSession = Depends(get_db),
    _admin=Depends(require_admin),
):
    existing = await db.execute(select(Department).where(Department.code == payload.code.upper()))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=409, detail="Department code already exists")
    dept = Department(**payload.model_dump(exclude={"code"}), code=payload.code.upper())
    db.add(dept)
    await db.commit()
    await db.refresh(dept)
    return _serialize_dept(dept)


@router.patch("/{department_id}")
async def update_department(
    department_id: UUID,
    payload: DepartmentUpdate,
    db: AsyncSession = Depends(get_db),
    _admin=Depends(require_admin),
):
    result = await db.execute(select(Department).where(Department.id == department_id))
    dept = result.scalar_one_or_none()
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    for field, value in payload.model_dump(exclude_none=True).items():
        setattr(dept, field, value)
    await db.commit()
    await db.refresh(dept)
    return _serialize_dept(dept)
