"""Water, Energy, Environment, Transport, Incidents, Notifications and Reports routes."""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional
from uuid import UUID

import csv
import io
from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import StreamingResponse
from app.models.complaint import Complaint
from pydantic import BaseModel, Field
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import get_current_user, require_officer
from app.models.infrastructure import (
    WaterMeter, WaterReading, EnergyMeter, EnergyReading,
    EnvironmentSensor, AirQualityReading,
    TransportRoute, TransportStop, ServiceDisruption,
    Incident, IncidentUpdate, Notification,
)
from app.models.user import User

# ─── WATER ────────────────────────────────────────────────────────────────────

water_router = APIRouter()


class WaterReadingCreate(BaseModel):
    meter_id: UUID
    consumption_liters: float = Field(..., ge=0)
    quality_score: Optional[float] = Field(None, ge=0, le=100)
    ph_level: Optional[float] = Field(None, ge=0, le=14)
    turbidity: Optional[float] = Field(None, ge=0)
    recorded_at: Optional[datetime] = None


@water_router.get("/meters")
async def list_water_meters(db: AsyncSession = Depends(get_db), _=Depends(get_current_user)):
    meters = (await db.execute(select(WaterMeter).where(WaterMeter.is_active == True))).scalars().all()
    return [
        {"id": str(m.id), "meter_number": m.meter_number, "address": m.address,
         "meter_type": m.meter_type, "latitude": m.latitude, "longitude": m.longitude}
        for m in meters
    ]


@water_router.get("/readings")
async def list_water_readings(
    meter_id: Optional[UUID] = None,
    is_anomaly: Optional[bool] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    db: AsyncSession = Depends(get_db),
    _=Depends(get_current_user),
):
    query = select(WaterReading).order_by(WaterReading.recorded_at.desc())
    if meter_id:
        query = query.where(WaterReading.meter_id == meter_id)
    if is_anomaly is not None:
        query = query.where(WaterReading.is_anomaly == is_anomaly)
    total = (await db.execute(select(func.count()).select_from(query.subquery()))).scalar_one()
    readings = (await db.execute(query.offset((page - 1) * page_size).limit(page_size))).scalars().all()
    return {
        "items": [
            {"id": str(r.id), "meter_id": str(r.meter_id),
             "consumption_liters": r.consumption_liters,
             "quality_score": r.quality_score,
             "ph_level": r.ph_level,
             "is_anomaly": r.is_anomaly,
             "recorded_at": r.recorded_at.isoformat()}
            for r in readings
        ],
        "total": total,
    }


@water_router.post("/readings", status_code=201)
async def create_water_reading(payload: WaterReadingCreate, db: AsyncSession = Depends(get_db), _=Depends(require_officer)):
    reading = WaterReading(
        **payload.model_dump(exclude_none=True),
        recorded_at=payload.recorded_at or datetime.now(timezone.utc),
    )
    db.add(reading)
    await db.commit()
    return {"message": "Reading recorded", "id": str(reading.id)}


# ─── ENERGY ───────────────────────────────────────────────────────────────────

energy_router = APIRouter()


class EnergyReadingCreate(BaseModel):
    meter_id: UUID
    consumption_kwh: float = Field(..., ge=0)
    demand_kw: Optional[float] = Field(None, ge=0)
    power_factor: Optional[float] = Field(None, ge=0, le=1)
    recorded_at: Optional[datetime] = None
    is_peak_period: bool = False


@energy_router.get("/meters")
async def list_energy_meters(db: AsyncSession = Depends(get_db), _=Depends(get_current_user)):
    meters = (await db.execute(select(EnergyMeter).where(EnergyMeter.is_active == True))).scalars().all()
    return [
        {"id": str(m.id), "meter_number": m.meter_number, "building_name": m.building_name,
         "address": m.address, "meter_type": m.meter_type}
        for m in meters
    ]


@energy_router.get("/readings")
async def list_energy_readings(
    meter_id: Optional[UUID] = None,
    is_anomaly: Optional[bool] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    db: AsyncSession = Depends(get_db),
    _=Depends(get_current_user),
):
    query = select(EnergyReading).order_by(EnergyReading.recorded_at.desc())
    if meter_id:
        query = query.where(EnergyReading.meter_id == meter_id)
    if is_anomaly is not None:
        query = query.where(EnergyReading.is_anomaly == is_anomaly)
    total = (await db.execute(select(func.count()).select_from(query.subquery()))).scalar_one()
    readings = (await db.execute(query.offset((page - 1) * page_size).limit(page_size))).scalars().all()
    return {
        "items": [
            {"id": str(r.id), "meter_id": str(r.meter_id),
             "consumption_kwh": r.consumption_kwh,
             "demand_kw": r.demand_kw,
             "is_anomaly": r.is_anomaly,
             "is_peak_period": r.is_peak_period,
             "recorded_at": r.recorded_at.isoformat()}
            for r in readings
        ],
        "total": total,
    }


@energy_router.post("/readings", status_code=201)
async def create_energy_reading(payload: EnergyReadingCreate, db: AsyncSession = Depends(get_db), _=Depends(require_officer)):
    reading = EnergyReading(
        **payload.model_dump(exclude_none=True),
        recorded_at=payload.recorded_at or datetime.now(timezone.utc),
    )
    db.add(reading)
    await db.commit()
    return {"message": "Reading recorded", "id": str(reading.id)}


# ─── ENVIRONMENT ──────────────────────────────────────────────────────────────

environment_router = APIRouter()


@environment_router.get("/sensors")
async def list_sensors(db: AsyncSession = Depends(get_db), _=Depends(get_current_user)):
    sensors = (await db.execute(select(EnvironmentSensor).where(EnvironmentSensor.is_active == True))).scalars().all()
    return [
        {"id": str(s.id), "sensor_code": s.sensor_code, "name": s.name,
         "sensor_type": s.sensor_type, "latitude": s.latitude, "longitude": s.longitude}
        for s in sensors
    ]


@environment_router.get("/air-quality")
async def list_air_quality(
    sensor_id: Optional[UUID] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    db: AsyncSession = Depends(get_db),
    _=Depends(get_current_user),
):
    query = select(AirQualityReading).order_by(AirQualityReading.recorded_at.desc())
    if sensor_id:
        query = query.where(AirQualityReading.sensor_id == sensor_id)
    total = (await db.execute(select(func.count()).select_from(query.subquery()))).scalar_one()
    readings = (await db.execute(query.offset((page - 1) * page_size).limit(page_size))).scalars().all()
    return {
        "items": [
            {"id": str(r.id), "sensor_id": str(r.sensor_id), "aqi": r.aqi,
             "pm25": r.pm25, "pm10": r.pm10, "co2_ppm": r.co2_ppm,
             "temperature_c": r.temperature_c, "humidity_pct": r.humidity_pct,
             "recorded_at": r.recorded_at.isoformat()}
            for r in readings
        ],
        "total": total,
    }


class AirQualityReadingCreate(BaseModel):
    sensor_id: UUID
    aqi: float = Field(..., ge=0, le=500)
    pm25: Optional[float] = Field(None, ge=0)
    pm10: Optional[float] = Field(None, ge=0)
    co2_ppm: Optional[float] = Field(None, ge=0)
    no2_ppb: Optional[float] = Field(None, ge=0)
    temperature_c: Optional[float] = None
    humidity_pct: Optional[float] = Field(None, ge=0, le=100)
    recorded_at: Optional[datetime] = None


@environment_router.post("/readings", status_code=201)
async def create_air_quality_reading(
    payload: AirQualityReadingCreate,
    db: AsyncSession = Depends(get_db),
    _=Depends(require_officer),
):
    """Ingest a validated air quality observation."""
    reading = AirQualityReading(
        **payload.model_dump(exclude_none=True),
        recorded_at=payload.recorded_at or datetime.now(timezone.utc),
    )
    db.add(reading)
    await db.commit()
    return {"message": "Air quality reading recorded", "id": str(reading.id), "aqi": reading.aqi}


# ─── TRANSPORT ────────────────────────────────────────────────────────────────

transport_router = APIRouter()


@transport_router.get("/routes")
async def list_routes(db: AsyncSession = Depends(get_db), _=Depends(get_current_user)):
    routes = (await db.execute(select(TransportRoute).where(TransportRoute.is_active == True))).scalars().all()
    return [
        {"id": str(r.id), "route_number": r.route_number, "name": r.name, "route_type": r.route_type}
        for r in routes
    ]


@transport_router.get("/routes/{route_id}/stops")
async def list_stops(route_id: UUID, db: AsyncSession = Depends(get_db), _=Depends(get_current_user)):
    stops = (await db.execute(
        select(TransportStop).where(TransportStop.route_id == route_id).order_by(TransportStop.sequence)
    )).scalars().all()
    return [
        {"id": str(s.id), "stop_name": s.stop_name, "sequence": s.sequence,
         "latitude": s.latitude, "longitude": s.longitude, "is_terminus": s.is_terminus}
        for s in stops
    ]


@transport_router.get("/disruptions")
async def list_disruptions(db: AsyncSession = Depends(get_db), _=Depends(get_current_user)):
    disruptions = (await db.execute(
        select(ServiceDisruption).where(ServiceDisruption.is_resolved == False).order_by(ServiceDisruption.start_time.desc())
    )).scalars().all()
    return [
        {"id": str(d.id), "route_id": str(d.route_id), "title": d.title,
         "disruption_type": d.disruption_type, "start_time": d.start_time.isoformat()}
        for d in disruptions
    ]


class ServiceDisruptionCreate(BaseModel):
    route_id: UUID
    title: str = Field(..., min_length=3, max_length=300)
    description: str = Field(..., min_length=5)
    disruption_type: str = "delay"
    start_time: Optional[datetime] = None


@transport_router.post("/disruptions", status_code=201)
async def create_disruption(
    payload: ServiceDisruptionCreate,
    db: AsyncSession = Depends(get_db),
    _=Depends(require_officer),
):
    """Report a transit service disruption on a route."""
    disruption = ServiceDisruption(
        route_id=payload.route_id,
        title=payload.title,
        description=payload.description,
        disruption_type=payload.disruption_type,
        start_time=payload.start_time or datetime.now(timezone.utc),
    )
    db.add(disruption)
    await db.commit()
    return {"id": str(disruption.id), "title": disruption.title, "is_resolved": disruption.is_resolved}


@transport_router.patch("/disruptions/{disruption_id}/resolve")
async def resolve_disruption(
    disruption_id: UUID,
    db: AsyncSession = Depends(get_db),
    _=Depends(require_officer),
):
    """Mark a transit service disruption as resolved."""
    result = await db.execute(select(ServiceDisruption).where(ServiceDisruption.id == disruption_id))
    disruption = result.scalar_one_or_none()
    if not disruption:
        raise HTTPException(status_code=404, detail="Disruption not found")
    disruption.is_resolved = True
    disruption.end_time = datetime.now(timezone.utc)
    await db.commit()
    return {"id": str(disruption.id), "is_resolved": True}


# ─── INCIDENTS ────────────────────────────────────────────────────────────────

incidents_router = APIRouter()


class IncidentCreate(BaseModel):
    title: str = Field(..., min_length=5)
    description: str = Field(..., min_length=10)
    incident_type: str
    severity: str = "medium"
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    address: Optional[str] = None


class IncidentUpdatePayload(BaseModel):
    status: Optional[str] = None
    severity: Optional[str] = None


class IncidentUpdateCreate(BaseModel):
    content: str = Field(..., min_length=5)
    status_changed_to: Optional[str] = None


def _incident_ref() -> str:
    import secrets, string, datetime
    alphabet = string.ascii_uppercase + string.digits
    return f"INC-{datetime.date.today().year}-{''.join(secrets.choice(alphabet) for _ in range(8))}"


@incidents_router.get("")
async def list_incidents(
    status: Optional[str] = None,
    severity: Optional[str] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    _=Depends(get_current_user),
):
    query = select(Incident).order_by(Incident.created_at.desc())
    if status:
        query = query.where(Incident.status == status)
    if severity:
        query = query.where(Incident.severity == severity)
    total = (await db.execute(select(func.count()).select_from(query.subquery()))).scalar_one()
    incidents = (await db.execute(query.offset((page - 1) * page_size).limit(page_size))).scalars().all()
    return {
        "items": [
            {"id": str(i.id), "reference_number": i.reference_number, "title": i.title,
             "incident_type": i.incident_type, "severity": i.severity, "status": i.status,
             "address": i.address, "created_at": i.created_at.isoformat()}
            for i in incidents
        ],
        "total": total,
    }


@incidents_router.post("", status_code=201)
async def create_incident(
    payload: IncidentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    incident = Incident(
        **payload.model_dump(exclude_none=True),
        reference_number=_incident_ref(),
        reported_by_id=current_user.id,
        status="reported",
    )
    db.add(incident)
    await db.commit()
    await db.refresh(incident)
    return {"id": str(incident.id), "reference_number": incident.reference_number}


@incidents_router.get("/{incident_id}")
async def get_incident(incident_id: UUID, db: AsyncSession = Depends(get_db), _=Depends(get_current_user)):
    result = await db.execute(select(Incident).where(Incident.id == incident_id))
    incident = result.scalar_one_or_none()
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")
    return {
        "id": str(incident.id), "reference_number": incident.reference_number,
        "title": incident.title, "description": incident.description,
        "incident_type": incident.incident_type, "severity": incident.severity,
        "status": incident.status, "address": incident.address,
        "latitude": incident.latitude, "longitude": incident.longitude,
        "created_at": incident.created_at.isoformat(),
    }


@incidents_router.patch("/{incident_id}")
async def update_incident(
    incident_id: UUID,
    payload: IncidentUpdatePayload,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_officer),
):
    """Update incident status or severity (officer/admin/emergency)."""
    result = await db.execute(select(Incident).where(Incident.id == incident_id))
    incident = result.scalar_one_or_none()
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")

    if payload.status is not None:
        allowed_statuses = {"reported", "acknowledged", "responding", "contained", "resolved", "closed"}
        if payload.status not in allowed_statuses:
            raise HTTPException(status_code=422, detail="Invalid incident status")
        incident.status = payload.status
        if payload.status in {"resolved", "closed"} and incident.resolved_at is None:
            incident.resolved_at = datetime.now(timezone.utc)
    if payload.severity is not None:
        allowed_severities = {"low", "medium", "high", "critical"}
        if payload.severity not in allowed_severities:
            raise HTTPException(status_code=422, detail="Invalid incident severity")
        incident.severity = payload.severity

    await db.commit()
    return {
        "id": str(incident.id),
        "status": incident.status,
        "severity": incident.severity,
        "resolved_at": incident.resolved_at.isoformat() if incident.resolved_at else None,
    }


@incidents_router.get("/{incident_id}/updates")
async def list_incident_updates(
    incident_id: UUID,
    db: AsyncSession = Depends(get_db),
    _=Depends(get_current_user),
):
    """List chronological timeline updates for an incident."""
    updates = (
        await db.execute(
            select(IncidentUpdate)
            .where(IncidentUpdate.incident_id == incident_id)
            .order_by(IncidentUpdate.created_at.asc())
        )
    ).scalars().all()
    return [
        {
            "id": str(u.id),
            "incident_id": str(u.incident_id),
            "user_id": str(u.user_id),
            "content": u.content,
            "status_changed_to": u.status_changed_to,
            "created_at": u.created_at.isoformat() if u.created_at else None,
        }
        for u in updates
    ]


@incidents_router.post("/{incident_id}/updates", status_code=201)
async def add_incident_update(
    incident_id: UUID,
    payload: IncidentUpdateCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(Incident).where(Incident.id == incident_id))
    incident = result.scalar_one_or_none()
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")

    if payload.status_changed_to:
        if current_user.role not in {"officer", "emergency", "admin", "super_admin"}:
            raise HTTPException(
                status_code=403,
                detail="Only authorized responders or admins can change incident status",
            )
        allowed_incident_statuses = {
            "reported", "acknowledged", "responding", "contained", "resolved", "closed"
        }
        if payload.status_changed_to not in allowed_incident_statuses:
            raise HTTPException(status_code=422, detail="Invalid incident status")
        incident.status = payload.status_changed_to
        if payload.status_changed_to in {"resolved", "closed"} and incident.resolved_at is None:
            incident.resolved_at = datetime.now(timezone.utc)

    update = IncidentUpdate(
        incident_id=incident_id,
        user_id=current_user.id,
        content=payload.content,
        status_changed_to=payload.status_changed_to,
    )
    db.add(update)
    await db.commit()
    return {"message": "Update added"}


# ─── NOTIFICATIONS ────────────────────────────────────────────────────────────

notifications_router = APIRouter()


@notifications_router.get("")
async def list_notifications(
    is_read: Optional[bool] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = select(Notification).where(Notification.user_id == current_user.id)
    if is_read is not None:
        query = query.where(Notification.is_read == is_read)
    total = (await db.execute(select(func.count()).select_from(query.subquery()))).scalar_one()
    notifs = (await db.execute(query.order_by(Notification.created_at.desc()).offset((page - 1) * page_size).limit(page_size))).scalars().all()
    return {
        "items": [
            {"id": str(n.id), "title": n.title, "message": n.message,
             "notification_type": n.notification_type, "is_read": n.is_read,
             "created_at": n.created_at.isoformat()}
            for n in notifs
        ],
        "total": total,
        "unread_count": (await db.execute(select(func.count(Notification.id)).where(
            Notification.user_id == current_user.id, Notification.is_read == False
        ))).scalar_one(),
    }


@notifications_router.get("/unread-count")
async def get_unread_notification_count(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Return unread notification count for header badge polling."""
    unread = (
        await db.execute(
            select(func.count(Notification.id)).where(
                Notification.user_id == current_user.id,
                Notification.is_read == False,
            )
        )
    ).scalar_one()
    return {"unread_count": unread}


@notifications_router.patch("/{notification_id}/read", status_code=204)
async def mark_read(notification_id: UUID, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    result = await db.execute(select(Notification).where(Notification.id == notification_id, Notification.user_id == current_user.id))
    notif = result.scalar_one_or_none()
    if notif:
        notif.is_read = True
        await db.commit()


@notifications_router.post("/mark-all-read", status_code=204)
async def mark_all_read(db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    from sqlalchemy import update
    await db.execute(
        update(Notification).where(Notification.user_id == current_user.id, Notification.is_read == False).values(is_read=True)
    )
    await db.commit()


# ─── REPORTS ─────────────────────────────────────────────────────────────────

reports_router = APIRouter()


@reports_router.get("/summary")
async def get_report_summary(
    report_type: str = Query("complaints"),
    db: AsyncSession = Depends(get_db),
    _=Depends(get_current_user),
):
    """Generate a summary report."""
    if report_type == "complaints":
        status_counts = (await db.execute(
            select(Complaint.status, func.count(Complaint.id)).group_by(Complaint.status)
        )).all()
        category_counts = (await db.execute(
            select(Complaint.category, func.count(Complaint.id)).group_by(Complaint.category)
        )).all()
        return {
            "report_type": "complaints",
            "by_status": {row[0]: row[1] for row in status_counts},
            "by_category": {row[0]: row[1] for row in category_counts},
        }
    if report_type == "traffic":
        from app.models.traffic import TrafficObservation, TrafficIncident
        level_counts = (
            await db.execute(
                select(TrafficObservation.congestion_level, func.count(TrafficObservation.id))
                .group_by(TrafficObservation.congestion_level)
            )
        ).all()
        incident_counts = (
            await db.execute(
                select(TrafficIncident.severity, func.count(TrafficIncident.id))
                .group_by(TrafficIncident.severity)
            )
        ).all()
        return {
            "report_type": "traffic",
            "by_congestion_level": {row[0]: row[1] for row in level_counts},
            "incidents_by_severity": {row[0]: row[1] for row in incident_counts},
        }
    if report_type == "waste":
        from app.models.waste import WasteBin
        zone_counts = (
            await db.execute(
                select(WasteBin.zone, func.count(WasteBin.id)).group_by(WasteBin.zone)
            )
        ).all()
        urgent_bins = (
            await db.execute(
                select(func.count(WasteBin.id)).where(WasteBin.fill_level_percent >= 80)
            )
        ).scalar_one()
        return {
            "report_type": "waste",
            "by_zone": {(row[0] or "unassigned"): row[1] for row in zone_counts},
            "bins_needing_collection": urgent_bins,
        }
    raise HTTPException(status_code=400, detail=f"Unsupported report_type: {report_type}")


@reports_router.get("/export")
async def export_report_csv(
    report_type: str = Query("complaints"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Export summary metrics as a downloadable CSV file."""
    summary = await get_report_summary(report_type=report_type, db=db, _=current_user)
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["section", "key", "value"])
    for key, val in summary.items():
        if key == "report_type":
            continue
        if isinstance(val, dict):
            for sub_k, sub_v in val.items():
                writer.writerow([key, sub_k, sub_v])
        else:
            writer.writerow(["summary", key, val])
    buf.seek(0)
    return StreamingResponse(
        iter([buf.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename={report_type}_report.csv"},
    )
