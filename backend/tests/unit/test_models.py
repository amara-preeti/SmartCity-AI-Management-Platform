"""Unit tests for SQLAlchemy models."""
import uuid
from app.models.user import User, Department
from app.models.complaint import Complaint
from app.models.traffic import TrafficObservation, TrafficIncident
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
        title="Pothole in Ward 4",
        description="Deep pothole causing hazards",
        category="road_infrastructure",
        status="submitted",
        priority="high",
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
        capacity_liters=240,
        current_fill_percentage=75.5,
        status="active",
        latitude=12.9716,
        longitude=77.5946,
    )
    assert bin_obj.bin_code == "BIN-101"
    assert bin_obj.current_fill_percentage == 75.5


def test_environment_sensor_model():
    sensor = EnvironmentSensor(
        id=uuid.uuid4(),
        sensor_code="ENV-01",
        sensor_type="air_quality",
        station_name="City Center Station",
        status="online",
        latitude=12.97,
        longitude=77.59,
    )
    assert sensor.sensor_code == "ENV-01"
    assert sensor.status == "online"
