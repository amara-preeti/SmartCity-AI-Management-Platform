"""Analytics and KPI dashboard routes."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.complaint import Complaint
from app.models.infrastructure import Incident, WaterReading, EnergyReading, AirQualityReading
from app.models.waste import WasteBin
from app.models.traffic import TrafficObservation
from app.models.user import User
from app.utils.cache import TTLCache

router = APIRouter()
_dashboard_cache = TTLCache(default_ttl_seconds=30.0)


@router.get("/dashboard")
async def get_dashboard_stats(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Return KPI stats for the main dashboard."""
    cached = _dashboard_cache.get("dashboard_stats")
    if cached is not None:
        return cached
    # Aggregate platform-wide metrics

    # Complaints summary
    total_complaints = (await db.execute(select(func.count(Complaint.id)))).scalar_one()
    open_complaints = (
        await db.execute(
            select(func.count(Complaint.id)).where(
                Complaint.status.in_(["submitted", "acknowledged", "in_progress"])
            )
        )
    ).scalar_one()
    resolved_complaints = (
        await db.execute(
            select(func.count(Complaint.id)).where(Complaint.status == "resolved")
        )
    ).scalar_one()

    # Active incidents
    active_incidents = (
        await db.execute(
            select(func.count(Incident.id)).where(
                Incident.status.not_in(["resolved", "closed"])
            )
        )
    ).scalar_one()

    # Waste bins needing collection
    bins_needing_collection = (
        await db.execute(
            select(func.count(WasteBin.id)).where(WasteBin.fill_level_percent >= 80)
        )
    ).scalar_one()

    # Average complaint resolution rate
    total_users = (await db.execute(select(func.count(User.id)).where(User.is_active == True))).scalar_one()

    # Complaint by category
    category_result = await db.execute(
        select(Complaint.category, func.count(Complaint.id))
        .group_by(Complaint.category)
        .order_by(func.count(Complaint.id).desc())
    )
    complaints_by_category = [
        {"category": row[0], "count": row[1]} for row in category_result.all()
    ]

    # Complaint by status
    status_result = await db.execute(
        select(Complaint.status, func.count(Complaint.id)).group_by(Complaint.status)
    )
    complaints_by_status = [
        {"status": row[0], "count": row[1]} for row in status_result.all()
    ]

    payload = {
        "complaints": {
            "total": total_complaints,
            "open": open_complaints,
            "resolved": resolved_complaints,
            "resolution_rate": round(resolved_complaints / max(total_complaints, 1) * 100, 1),
        },
        "incidents": {"active": active_incidents},
        "waste": {"bins_needing_collection": bins_needing_collection},
        "users": {"total_active": total_users},
        "charts": {
            "complaints_by_category": complaints_by_category,
            "complaints_by_status": complaints_by_status,
        },
    }
    _dashboard_cache.set("dashboard_stats", payload)
    return payload


@router.get("/complaints/trend")
async def complaint_trend(
    days: int = Query(30, ge=7, le=365),
    db: AsyncSession = Depends(get_db),
    _=Depends(get_current_user),
):
    """Daily complaint submission trend for the past N days."""
    since = datetime.now(timezone.utc) - timedelta(days=days)
    bind = db.get_bind() if hasattr(db, "get_bind") else None
    dialect_name = bind.dialect.name if bind is not None else "postgresql"
    day_expr = (
        func.strftime("%Y-%m-%d", Complaint.created_at)
        if dialect_name == "sqlite"
        else func.date_trunc("day", Complaint.created_at)
    )
    result = await db.execute(
        select(
            day_expr.label("day"),
            func.count(Complaint.id).label("count"),
        )
        .where(Complaint.created_at >= since)
        .group_by("day")
        .order_by("day")
    )
    return [
        {
            "date": row.day if isinstance(row.day, str) else row.day.date().isoformat(),
            "count": row.count,
        }
        for row in result.all()
    ]


@router.get("/traffic/summary")
async def traffic_summary(
    db: AsyncSession = Depends(get_db),
    _=Depends(get_current_user),
):
    """Latest traffic congestion summary by location."""
    result = await db.execute(
        select(TrafficObservation)
        .order_by(TrafficObservation.recorded_at.desc())
        .limit(20)
    )
    obs = result.scalars().all()
    return [
        {
            "location": o.location_name,
            "congestion_level": o.congestion_level,
            "congestion_score": o.congestion_score,
            "vehicle_count": o.vehicle_count,
            "recorded_at": o.recorded_at.isoformat(),
        }
        for o in obs
    ]
