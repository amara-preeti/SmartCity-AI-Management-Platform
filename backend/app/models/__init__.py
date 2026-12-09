"""Model package — imports all models so SQLAlchemy can discover them."""
from app.models.user import User, Department
from app.models.complaint import Complaint, ComplaintComment, ComplaintAttachment
from app.models.traffic import TrafficObservation, TrafficIncident, TrafficAlert
from app.models.waste import WasteBin, WasteCollection, CollectionRoute
from app.models.infrastructure import (
    WaterMeter, WaterReading,
    EnergyMeter, EnergyReading,
    EnvironmentSensor, AirQualityReading,
    TransportRoute, TransportStop, ServiceDisruption,
    Incident, IncidentUpdate,
    Notification,
    AuditLog,
    AIModelMetadata,
)

__all__ = [
    "User", "Department",
    "Complaint", "ComplaintComment", "ComplaintAttachment",
    "TrafficObservation", "TrafficIncident", "TrafficAlert",
    "WasteBin", "WasteCollection", "CollectionRoute",
    "WaterMeter", "WaterReading",
    "EnergyMeter", "EnergyReading",
    "EnvironmentSensor", "AirQualityReading",
    "TransportRoute", "TransportStop", "ServiceDisruption",
    "Incident", "IncidentUpdate",
    "Notification",
    "AuditLog",
    "AIModelMetadata",
]
