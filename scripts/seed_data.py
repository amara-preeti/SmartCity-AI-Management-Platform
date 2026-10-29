"""Database seeder — creates demo users, departments, complaints, sensors, and incidents."""
from __future__ import annotations

import asyncio
import os
import random
import sys
import uuid
from datetime import datetime, timedelta, timezone

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
os.chdir(os.path.join(os.path.dirname(__file__), '..', 'backend'))

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://smartcity_user:smartcity_pass@localhost:5432/smartcity_db")


async def seed_all():
    engine = create_async_engine(DATABASE_URL, echo=False)
    session_factory = async_sessionmaker(engine, expire_on_commit=False)

    async with session_factory() as session:
        await seed_departments(session)
        await seed_users(session)
        await seed_complaints(session)
        await seed_waste_bins(session)
        await seed_traffic_observations(session)
        await seed_environment_sensors(session)
        await seed_transport_routes(session)
        await seed_incidents(session)
        await session.commit()
        print("✅ Seeding complete!")

    await engine.dispose()


async def seed_departments(session: AsyncSession):
    from app.models.user import Department
    from sqlalchemy import select

    existing = (await session.execute(select(Department))).scalars().first()
    if existing:
        print("  ⏭️ Departments already seeded")
        return

    departments = [
        Department(id=uuid.uuid4(), name="Roads & Infrastructure", code="ROADS", email="roads@smartcity.gov", phone="1800-001-0001"),
        Department(id=uuid.uuid4(), name="Water Supply", code="WATER", email="water@smartcity.gov", phone="1800-001-0002"),
        Department(id=uuid.uuid4(), name="Electricity & Energy", code="ENERGY", email="energy@smartcity.gov", phone="1800-001-0003"),
        Department(id=uuid.uuid4(), name="Waste Management", code="WASTE", email="waste@smartcity.gov", phone="1800-001-0004"),
        Department(id=uuid.uuid4(), name="Environment", code="ENV", email="env@smartcity.gov", phone="1800-001-0005"),
        Department(id=uuid.uuid4(), name="Public Transport", code="TRANS", email="transport@smartcity.gov", phone="1800-001-0006"),
        Department(id=uuid.uuid4(), name="Emergency Services", code="EMRG", email="emergency@smartcity.gov", phone="100"),
    ]
    session.add_all(departments)
    await session.flush()
    print(f"  ✅ Created {len(departments)} departments")


async def seed_users(session: AsyncSession):
    from app.models.user import User
    from app.core.security import get_password_hash
    from sqlalchemy import select

    existing = (await session.execute(select(User))).scalars().first()
    if existing:
        print("  ⏭️ Users already seeded")
        return

    users = [
        User(email="admin@smartcity.gov", full_name="System Administrator", role="admin",
             hashed_password=get_password_hash("Admin@123456"), is_active=True, is_verified=True),
        User(email="officer@smartcity.gov", full_name="Department Officer", role="officer",
             hashed_password=get_password_hash("Officer@123456"), is_active=True, is_verified=True),
        User(email="emergency@smartcity.gov", full_name="Emergency Coordinator", role="emergency",
             hashed_password=get_password_hash("Emergency@123456"), is_active=True, is_verified=True),
        User(email="citizen@example.com", full_name="Demo Citizen", role="citizen",
             hashed_password=get_password_hash("Citizen@123456"), is_active=True, is_verified=True),
        User(email="alice@example.com", full_name="Alice Johnson", role="citizen",
             hashed_password=get_password_hash("Citizen@123456"), is_active=True, is_verified=True),
        User(email="bob@example.com", full_name="Bob Smith", role="citizen",
             hashed_password=get_password_hash("Citizen@123456"), is_active=True, is_verified=True),
    ]
    session.add_all(users)
    await session.flush()
    print(f"  ✅ Created {len(users)} users")


async def seed_complaints(session: AsyncSession):
    from app.models.complaint import Complaint
    from app.models.user import User
    from sqlalchemy import select
    import string

    existing = (await session.execute(select(Complaint))).scalars().first()
    if existing:
        print("  ⏭️ Complaints already seeded")
        return

    citizen = (await session.execute(select(User).where(User.email == "citizen@example.com"))).scalar_one_or_none()
    if not citizen:
        return

    categories = ['road_infrastructure','water_supply','electricity','waste_management','environment','public_transport','noise_pollution','other']
    statuses = ['submitted','acknowledged','in_progress','resolved','resolved','closed']
    priorities = ['low','medium','medium','high','urgent']

    sample_titles = [
        "Pothole on Main Street causing accidents",
        "Water leakage from broken pipe near park",
        "Street light not working for 3 days",
        "Overflowing garbage bin near market",
        "Illegal dumping in residential area",
        "Bus stop shelter in poor condition",
        "Loud construction noise after midnight",
        "Stray dogs near school creating menace",
        "Broken footpath causing injuries",
        "Sewage overflow on residential street",
    ]

    complaints = []
    for i, title in enumerate(sample_titles):
        suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
        complaints.append(Complaint(
            reference_number=f"CMP-2024-{suffix}",
            title=title,
            description=f"Detailed description of the issue: {title}. This has been a recurring problem in the area and needs immediate attention from the concerned department.",
            category=categories[i % len(categories)],
            status=statuses[i % len(statuses)],
            priority=priorities[i % len(priorities)],
            address=f"{10+i} Sample Road, Ward {i+1}, City",
            latitude=28.6139 + (random.random() - 0.5) * 0.1,
            longitude=77.2090 + (random.random() - 0.5) * 0.1,
            ward=f"Ward {i+1}",
            citizen_id=citizen.id,
        ))

    session.add_all(complaints)
    await session.flush()
    print(f"  ✅ Created {len(complaints)} sample complaints")


async def seed_waste_bins(session: AsyncSession):
    from app.models.waste import WasteBin
    from sqlalchemy import select

    existing = (await session.execute(select(WasteBin))).scalars().first()
    if existing:
        print("  ⏭️ Waste bins already seeded")
        return

    zones = ['North', 'South', 'East', 'West', 'Central']
    bin_types = ['general', 'recyclable', 'organic']
    bins = []
    for i in range(30):
        fill = random.uniform(10, 100)
        bins.append(WasteBin(
            bin_code=f"BIN-{1000+i}",
            bin_type=random.choice(bin_types),
            address=f"Junction {i+1}, {random.choice(zones)} District",
            latitude=28.6139 + (random.random() - 0.5) * 0.2,
            longitude=77.2090 + (random.random() - 0.5) * 0.2,
            capacity_liters=random.choice([120, 240, 480, 1100]),
            fill_level_percent=round(fill, 1),
            requires_collection=fill >= 80,
            ward=f"Ward {random.randint(1, 10)}",
            zone=random.choice(zones),
            is_active=True,
        ))
    session.add_all(bins)
    await session.flush()
    print(f"  ✅ Created {len(bins)} waste bins")


async def seed_traffic_observations(session: AsyncSession):
    from app.models.traffic import TrafficObservation
    from sqlalchemy import select

    existing = (await session.execute(select(TrafficObservation))).scalars().first()
    if existing:
        print("  ⏭️ Traffic observations already seeded")
        return

    locations = [
        ("Connaught Place Junction", 28.6315, 77.2167),
        ("India Gate Circle", 28.6129, 77.2295),
        ("Nehru Place Flyover", 28.5494, 77.2514),
        ("Lajpat Nagar Crossing", 28.5672, 77.2357),
        ("Karol Bagh Chowk", 28.6519, 77.1909),
    ]
    levels = ['free_flow','light','moderate','heavy','standstill']
    obs = []
    now = datetime.now(timezone.utc)
    for i in range(50):
        name, lat, lng = random.choice(locations)
        level = random.choice(levels)
        score = {'free_flow':10,'light':30,'moderate':55,'heavy':75,'standstill':95}[level] + random.uniform(-5,5)
        obs.append(TrafficObservation(
            location_name=name,
            latitude=lat + (random.random()-0.5)*0.01,
            longitude=lng + (random.random()-0.5)*0.01,
            vehicle_count=random.randint(50, 2000),
            average_speed_kmh=random.uniform(5, 60),
            congestion_level=level,
            congestion_score=max(0, min(100, score)),
            recorded_at=now - timedelta(hours=i),
            source="demo",
        ))
    session.add_all(obs)
    await session.flush()
    print(f"  ✅ Created {len(obs)} traffic observations")


async def seed_environment_sensors(session: AsyncSession):
    from app.models.infrastructure import EnvironmentSensor, AirQualityReading
    from sqlalchemy import select

    existing = (await session.execute(select(EnvironmentSensor))).scalars().first()
    if existing:
        print("  ⏭️ Environment sensors already seeded")
        return

    sensors = []
    locations = [("Connaught Place AQI", 28.6315, 77.2167), ("ITO AQI Station", 28.6272, 77.2466), ("Lodhi Road AQI", 28.5918, 77.2268)]
    for i, (name, lat, lng) in enumerate(locations):
        sensors.append(EnvironmentSensor(sensor_code=f"AQS-{i+1:03d}", name=name, sensor_type="air_quality", latitude=lat, longitude=lng, is_active=True))

    session.add_all(sensors)
    await session.flush()

    now = datetime.now(timezone.utc)
    readings = []
    for sensor in sensors:
        for j in range(24):
            readings.append(AirQualityReading(
                sensor_id=sensor.id,
                aqi=random.uniform(50, 200),
                pm25=random.uniform(10, 100),
                pm10=random.uniform(20, 150),
                co2_ppm=random.uniform(400, 800),
                temperature_c=random.uniform(20, 40),
                humidity_pct=random.uniform(30, 80),
                recorded_at=now - timedelta(hours=j),
            ))
    session.add_all(readings)
    await session.flush()
    print(f"  ✅ Created {len(sensors)} sensors with {len(readings)} air quality readings")


async def seed_transport_routes(session: AsyncSession):
    from app.models.infrastructure import TransportRoute, TransportStop
    from sqlalchemy import select

    existing = (await session.execute(select(TransportRoute))).scalars().first()
    if existing:
        print("  ⏭️ Transport routes already seeded")
        return

    routes_data = [
        ("DTC-101", "Connaught Place - AIIMS", "bus"),
        ("DTC-202", "Old Delhi - New Delhi Station", "bus"),
        ("METRO-YL", "Yellow Line - Samaypur Badli to Huda City Centre", "metro"),
        ("METRO-BL", "Blue Line - Dwarka to Noida/Vaishali", "metro"),
    ]
    routes = []
    for code, name, rtype in routes_data:
        routes.append(TransportRoute(route_number=code, name=name, route_type=rtype, is_active=True))
    session.add_all(routes)
    await session.flush()
    print(f"  ✅ Created {len(routes)} transport routes")


async def seed_incidents(session: AsyncSession):
    from app.models.infrastructure import Incident
    from app.models.user import User
    from sqlalchemy import select
    import string

    existing = (await session.execute(select(Incident))).scalars().first()
    if existing:
        print("  ⏭️ Incidents already seeded")
        return

    admin = (await session.execute(select(User).where(User.email == "admin@smartcity.gov"))).scalar_one_or_none()
    if not admin:
        return

    severities = ['low','medium','high','critical']
    statuses = ['reported','acknowledged','responding','resolved']
    types = ['Fire','Flood','Road Accident','Power Outage','Gas Leak','Infrastructure Failure']
    incidents = []
    for i in range(10):
        suffix = ''.join(random.choices(string.digits, k=5))
        incidents.append(Incident(
            reference_number=f"INC-2024-{suffix}",
            title=f"{random.choice(types)} at Location {i+1}",
            description=f"Emergency incident reported at location {i+1}. Immediate response required.",
            incident_type=random.choice(types),
            severity=random.choice(severities),
            status=random.choice(statuses),
            address=f"Sector {i+1}, City Area",
            latitude=28.6139 + (random.random()-0.5)*0.1,
            longitude=77.2090 + (random.random()-0.5)*0.1,
            reported_by_id=admin.id,
        ))
    session.add_all(incidents)
    await session.flush()
    print(f"  ✅ Created {len(incidents)} sample incidents")


if __name__ == "__main__":
    print("🌱 Seeding SmartCity database...")
    asyncio.run(seed_all())
