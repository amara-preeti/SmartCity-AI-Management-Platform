"""Unit tests for SQLAlchemy models."""
import uuid
from datetime import datetime, timezone
from app.models.user import User, Department
from app.models.complaint import Complaint
from app.models.traffic import TrafficObservation
from app.models.waste import WasteBin
from app.models.infrastructure import EnvironmentSensor, Incident


def test_user_model_instantiation():
    user_id = uuid.uuid4()
    user = User(
        id=user_id,
        email="test@smartcity.gov",
        full_name="Test Officer",
        role="officer",
        hashed_password="hashed_pw",
        is_active=True,
    )
    assert user.id == user_id
    assert user.email == "test@smartcity.gov"
    assert user.role == "officer"
    assert user.is_active is True


def test_department_model_instantiation():
    dept = Department(
        id=uuid.uuid4(),
        name="Transport Department",
        code="TRANS",
        email="trans@smartcity.gov",
    )
    assert dept.name == "Transport Department"
    assert dept.code == "TRANS"


def test_complaint_model_instantiation():
    comp = Complaint(
        id=uuid.uuid4(),
        reference_number="CMP-2026-00001",
        title="Pothole in Ward 4",
        description="Deep pothole causing hazards",
        category="road_infrastructure",
        status="submitted",
        priority="high",
        citizen_id=uuid.uuid4(),
        latitude=12.9716,
        longitude=77.5946,
    )
    assert comp.title == "Pothole in Ward 4"
    assert comp.category == "road_infrastructure"
    assert comp.status == "submitted"


def test_waste_bin_model():
    bin_obj = WasteBin(
        id=uuid.uuid4(),
        bin_code="BIN-101",
        bin_type="organic",
        address="100 Main St",
        capacity_liters=240.0,
        fill_level_percent=75.5,
        is_active=True,
        latitude=12.9716,
        longitude=77.5946,
    )
    assert bin_obj.bin_code == "BIN-101"
    assert bin_obj.fill_level_percent == 75.5
    assert bin_obj.is_active is True


def test_environment_sensor_model():
    sensor = EnvironmentSensor(
        id=uuid.uuid4(),
        sensor_code="ENV-01",
        sensor_type="air_quality",
        name="City Center Station",
        is_active=True,
        latitude=12.97,
        longitude=77.59,
    )
    assert sensor.sensor_code == "ENV-01"
    assert sensor.name == "City Center Station"
    assert sensor.is_active is True


def test_traffic_and_incident_models():
    obs = TrafficObservation(
        location_name="Central Junction",
        latitude=12.97,
        longitude=77.59,
        vehicle_count=120,
        congestion_level="moderate",
        congestion_score=55.0,
        recorded_at=datetime.now(timezone.utc),
    )
    inc = Incident(
        reference_number="INC-2026-00001",
        title="Water main leak",
        description="Pressure drop in zone 3",
        incident_type="utility",
        severity="high",
        status="reported",
        reported_by_id=uuid.uuid4(),
    )
    assert obs.congestion_score == 55.0
    assert inc.severity == "high"
