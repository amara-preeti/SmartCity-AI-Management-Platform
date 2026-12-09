"""Waste management routes."""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import get_current_user, require_officer
from app.models.waste import WasteBin, WasteCollection, CollectionRoute
from app.models.user import User

router = APIRouter()


class WasteBinCreate(BaseModel):
    bin_code: str
    bin_type: str = "general"
    address: str
    latitude: float
    longitude: float
    capacity_liters: float = 240.0
    ward: Optional[str] = None
    zone: Optional[str] = None


class FillLevelUpdate(BaseModel):
    fill_level_percent: float = Field(..., ge=0, le=100)


def _serialize_bin(b: WasteBin) -> dict:
    return {
        "id": str(b.id),
        "bin_code": b.bin_code,
        "bin_type": b.bin_type,
        "address": b.address,
        "latitude": b.latitude,
        "longitude": b.longitude,
        "capacity_liters": b.capacity_liters,
        "fill_level_percent": b.fill_level_percent,
        "requires_collection": b.requires_collection,
        "last_emptied": b.last_emptied.isoformat() if b.last_emptied else None,
        "ward": b.ward,
        "zone": b.zone,
        "is_active": b.is_active,
    }


@router.get("/bins")
async def list_bins(
    zone: Optional[str] = None,
    requires_collection: Optional[bool] = None,
    min_fill: Optional[float] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    db: AsyncSession = Depends(get_db),
    _=Depends(get_current_user),
):
    query = select(WasteBin).where(WasteBin.is_active == True)
    if zone:
        query = query.where(WasteBin.zone == zone)
    if requires_collection is not None:
        query = query.where(WasteBin.requires_collection == requires_collection)
    if min_fill is not None:
        query = query.where(WasteBin.fill_level_percent >= min_fill)

    total = (await db.execute(select(func.count()).select_from(query.subquery()))).scalar_one()
    bins = (await db.execute(query.order_by(WasteBin.fill_level_percent.desc()).offset((page - 1) * page_size).limit(page_size))).scalars().all()

    return {"items": [_serialize_bin(b) for b in bins], "total": total}


class CollectionNotesPayload(BaseModel):
    notes: Optional[str] = Field(None, max_length=500)


@router.post("/bins", status_code=201)
async def create_bin(payload: WasteBinCreate, db: AsyncSession = Depends(get_db), _=Depends(require_officer)):
    existing = await db.execute(select(WasteBin).where(WasteBin.bin_code == payload.bin_code))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=409, detail="Bin code already exists")
    bin_obj = WasteBin(**payload.model_dump())
    db.add(bin_obj)
    await db.commit()
    await db.refresh(bin_obj)
    return _serialize_bin(bin_obj)


@router.patch("/bins/{bin_id}/fill-level")
async def update_fill_level(
    bin_id: UUID,
    payload: FillLevelUpdate,
    db: AsyncSession = Depends(get_db),
    _=Depends(require_officer),
):
    result = await db.execute(select(WasteBin).where(WasteBin.id == bin_id))
    bin_obj = result.scalar_one_or_none()
    if not bin_obj:
        raise HTTPException(status_code=404, detail="Waste bin not found")

    bin_obj.fill_level_percent = payload.fill_level_percent
    bin_obj.requires_collection = payload.fill_level_percent >= 80
    bin_obj.last_reading = datetime.now(timezone.utc)
    await db.commit()
    return _serialize_bin(bin_obj)


@router.post("/bins/{bin_id}/collect", status_code=201)
async def record_collection(
    bin_id: UUID,
    payload: Optional[CollectionNotesPayload] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_officer),
):
    result = await db.execute(select(WasteBin).where(WasteBin.id == bin_id))
    bin_obj = result.scalar_one_or_none()
    if not bin_obj:
        raise HTTPException(status_code=404, detail="Waste bin not found")

    fill_before = bin_obj.fill_level_percent
    collection = WasteCollection(
        bin_id=bin_id,
        collected_at=datetime.now(timezone.utc),
        fill_level_before=fill_before,
        collected_liters=bin_obj.capacity_liters * fill_before / 100,
        collector_id=current_user.id,
        notes=payload.notes if payload else None,
    )
    bin_obj.fill_level_percent = 0.0
    bin_obj.requires_collection = False
    bin_obj.last_emptied = datetime.now(timezone.utc)
    db.add(collection)
    await db.commit()
    return {"message": "Collection recorded", "bin_code": bin_obj.bin_code, "fill_before": fill_before}


@router.get("/collections")
async def list_collections(
    bin_id: Optional[UUID] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    _=Depends(get_current_user),
):
    query = select(WasteCollection).order_by(WasteCollection.collected_at.desc())
    if bin_id:
        query = query.where(WasteCollection.bin_id == bin_id)
    total = (await db.execute(select(func.count()).select_from(query.subquery()))).scalar_one()
    collections = (await db.execute(query.offset((page - 1) * page_size).limit(page_size))).scalars().all()
    return {
        "items": [
            {"id": str(c.id), "bin_id": str(c.bin_id), "collected_at": c.collected_at.isoformat(),
             "fill_level_before": c.fill_level_before, "collected_liters": c.collected_liters}
            for c in collections
        ],
        "total": total,
    }


@router.get("/routes")
async def list_routes(db: AsyncSession = Depends(get_db), _=Depends(get_current_user)):
    routes = (await db.execute(select(CollectionRoute).where(CollectionRoute.is_active == True))).scalars().all()
    return [
        {"id": str(r.id), "route_name": r.route_name, "zone": r.zone,
         "scheduled_day": r.scheduled_day, "scheduled_time": r.scheduled_time}
        for r in routes
    ]
