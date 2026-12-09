"""Traffic management routes."""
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
from app.models.traffic import TrafficObservation, TrafficIncident, TrafficAlert
from app.models.user import User
from app.utils.sql import escape_like

router = APIRouter()


class TrafficObservationCreate(BaseModel):
    location_name: str = Field(..., min_length=2)
    latitude: float
    longitude: float
    vehicle_count: int = Field(0, ge=0)
    average_speed_kmh: Optional[float] = None
    congestion_level: str = "free_flow"
    congestion_score: float = Field(0.0, ge=0, le=100)
    weather_condition: Optional[str] = None
    recorded_at: Optional[datetime] = None


class TrafficIncidentCreate(BaseModel):
    incident_type: str
    description: str
    latitude: float
    longitude: float
    location_name: str
    severity: str = "medium"


@router.get("/observations")
async def list_observations(
    location: Optional[str] = None,
    congestion_level: Optional[str] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    db: AsyncSession = Depends(get_db),
    _=Depends(get_current_user),
):
    query = select(TrafficObservation).order_by(TrafficObservation.recorded_at.desc())
    if location:
        safe_loc = escape_like(location)
        query = query.where(TrafficObservation.location_name.ilike(f"%{safe_loc}%", escape="\\"))
    if congestion_level:
        query = query.where(TrafficObservation.congestion_level == congestion_level)

    total = (await db.execute(select(func.count()).select_from(query.subquery()))).scalar_one()
    obs = (await db.execute(query.offset((page - 1) * page_size).limit(page_size))).scalars().all()

    return {
        "items": [
            {
                "id": str(o.id),
                "location_name": o.location_name,
                "latitude": o.latitude,
                "longitude": o.longitude,
                "vehicle_count": o.vehicle_count,
                "average_speed_kmh": o.average_speed_kmh,
                "congestion_level": o.congestion_level,
                "congestion_score": o.congestion_score,
                "recorded_at": o.recorded_at.isoformat(),
            }
            for o in obs
        ],
        "total": total,
    }


@router.post("/observations", status_code=201)
async def create_observation(
    payload: TrafficObservationCreate,
    db: AsyncSession = Depends(get_db),
    _=Depends(require_officer),
):
    obs = TrafficObservation(
        **payload.model_dump(exclude_none=True),
        recorded_at=payload.recorded_at or datetime.now(timezone.utc),
    )
    db.add(obs)
    await db.commit()
    await db.refresh(obs)
    return {"id": str(obs.id), "location_name": obs.location_name, "congestion_level": obs.congestion_level}


@router.get("/incidents")
async def list_traffic_incidents(
    is_resolved: Optional[bool] = None,
    db: AsyncSession = Depends(get_db),
    _=Depends(get_current_user),
):
    query = select(TrafficIncident).order_by(TrafficIncident.created_at.desc())
    if is_resolved is not None:
        query = query.where(TrafficIncident.is_resolved == is_resolved)
    incidents = (await db.execute(query.limit(100))).scalars().all()
    return [
        {"id": str(i.id), "incident_type": i.incident_type, "description": i.description,
         "location_name": i.location_name, "severity": i.severity, "is_resolved": i.is_resolved,
         "created_at": i.created_at.isoformat()}
        for i in incidents
    ]


@router.post("/incidents", status_code=201)
async def create_traffic_incident(
    payload: TrafficIncidentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    incident = TrafficIncident(**payload.model_dump(), reported_by=current_user.id)
    db.add(incident)
    await db.commit()
    await db.refresh(incident)
    return {"id": str(incident.id), "location_name": incident.location_name}


@router.patch("/incidents/{incident_id}/resolve")
async def resolve_traffic_incident(
    incident_id: UUID,
    db: AsyncSession = Depends(get_db),
    _=Depends(require_officer),
):
    """Mark a traffic incident as resolved and stamp resolved_at."""
    result = await db.execute(select(TrafficIncident).where(TrafficIncident.id == incident_id))
    incident = result.scalar_one_or_none()
    if not incident:
        raise HTTPException(status_code=404, detail="Traffic incident not found")
    incident.is_resolved = True
    incident.resolved_at = datetime.now(timezone.utc)
    await db.commit()
    return {"id": str(incident.id), "is_resolved": True, "resolved_at": incident.resolved_at.isoformat()}


@router.get("/alerts")
async def list_traffic_alerts(db: AsyncSession = Depends(get_db), _=Depends(get_current_user)):
    alerts = (await db.execute(
        select(TrafficAlert).where(TrafficAlert.is_active == True).order_by(TrafficAlert.created_at.desc())
    )).scalars().all()
    return [
        {"id": str(a.id), "alert_type": a.alert_type, "message": a.message,
         "location_name": a.location_name, "severity": a.severity}
        for a in alerts
    ]
