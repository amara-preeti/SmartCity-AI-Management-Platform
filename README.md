# 🏙️ SmartCity AI Management Platform

[![Build Status](https://img.shields.io/github/actions/workflow/status/smartcity/ai-platform/ci.yml?branch=main&style=for-the-badge&logo=github)](https://github.com/smartcity/ai-platform/actions)
[![License: Proprietary](https://img.shields.io/badge/License-Proprietary-red.svg?style=for-the-badge)](#)
[![Python Version](https://img.shields.io/badge/Python-3.11%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![Node Version](https://img.shields.io/badge/Node-18%2B-green?style=for-the-badge&logo=node.js)](https://nodejs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18.3-61DAFB?style=for-the-badge&logo=react)](https://reactjs.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791?style=for-the-badge&logo=postgresql)](https://www.postgresql.org/)

> **A full-stack, AI-powered urban management platform that unifies city services, real-time analytics, GIS mapping, emergency response, and citizen engagement into a single intelligent dashboard.**

---

## 📋 Table of Contents

- [Problem Statement](#-problem-statement)
- [Features](#-features)
- [Architecture](#-architecture)
- [Technology Stack](#-technology-stack)
- [Prerequisites](#-prerequisites)
- [Quick Start](#-quick-start-5-commands)
- [Detailed Installation](#-detailed-installation)
- [Environment Variables](#-environment-variables)
- [Database Setup](#-database-setup--migrations)
- [Demo Accounts](#-demo-accounts)
- [Development Workflow](#-local-development-workflow)
- [Docker Compose](#-docker-compose-setup)
- [API Documentation](#-api-documentation)
- [Running Tests](#-running-tests)
- [AI Model Training](#-ai-model-training)
- [Deployment Guide](#-deployment-guide)
- [Troubleshooting](#-troubleshooting)
- [Security Considerations](#-security-considerations)
- [Limitations](#-known-limitations)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Problem Statement

Modern cities struggle with **fragmented infrastructure management**. Traffic data lives in one silo, waste collection in another, water systems in a third. City administrators lack a unified view to make data-driven decisions quickly. Citizens have no transparent window into service delivery. Emergency responders cannot coordinate across departments efficiently.

**SmartCity AI Management Platform** solves this by:

- **Centralising** all city department data into one secure, role-based platform
- **Applying AI/ML** to predict failures, optimise routes, and surface anomalies before they become crises
- **Empowering citizens** with transparent service request tracking and real-time notifications
- **Equipping officers** with a GIS-backed command view of every city asset and incident
- **Generating automated reports** to satisfy regulatory and audit requirements without manual effort

---

## ✨ Features

### 🔐 Authentication & Authorisation
- JWT-based authentication with refresh-token rotation
- Role-based access control (Admin / City Officer / Citizen)
- Multi-factor authentication (TOTP) support
- Session management with device tracking
- Password policies and account lockout protection

### 👤 Citizen Services
- Self-service grievance submission with photo attachments
- Real-time ticket tracking (open → in-progress → resolved)
- Citizen-facing public notices and city announcements
- Feedback and rating system for resolved issues
- SMS/email notification on status changes

### 🚦 Traffic Management
- Live traffic density heatmap on interactive GIS map
- Signal timing optimisation recommendations (AI-driven)
- Accident and road-closure incident logging
- Historical congestion analytics with hourly/daily/weekly views
- Vehicle count time-series forecasting (ARIMA + Prophet)

### 🗑️ Waste Management
- IoT bin fill-level monitoring dashboard
- AI-optimised garbage collection route planning
- Missed-collection complaint tracking
- Fleet vehicle GPS tracking on map
- Monthly waste-volume reporting and trend analysis

### 💧 Water Supply Management
- Zone-level water pressure and flow monitoring
- Pipe leak and burst detection (anomaly detection model)
- Scheduled maintenance request management
- Water quality parameter tracking (pH, turbidity, chlorine)
- Consumption trend analysis per ward

### ⚡ Energy Management
- Ward-level power consumption dashboard
- Outage incident creation and resolution tracking
- Renewable energy integration metrics (solar, wind)
- Peak demand forecasting (Gradient Boosting model)
- Carbon footprint reporting

### 🌿 Environment Monitoring
- Air Quality Index (AQI) per sensor station
- Noise pollution level monitoring
- Temperature and humidity zone maps
- Pollution spike alerting and threshold management
- Environmental compliance reporting

### 🚌 Public Transport
- Bus/metro route management and schedule overview
- Real-time vehicle location (mock feed in demo)
- Occupancy prediction per route and time slot
- Delay alerting and passenger notification integration
- Route performance analytics (on-time rate, ridership)

### 🚨 Emergency Services
- Incident Command Dashboard (police, fire, medical, disaster)
- Resource dispatch and availability tracking
- Multi-department incident collaboration board
- Incident severity classification (AI-assisted)
- Post-incident audit trail and PDF report generation

### 🤖 AI & Analytics
- Predictive maintenance scoring across all infrastructure domains
- Anomaly detection on sensor time-series data
- Natural language insight summaries (LLM integration ready)
- Configurable alert thresholds with ML-suggested baselines
- City-wide KPI scorecard with trend indicators

### 🗺️ GIS & Mapping
- Interactive Leaflet.js map with OSM tiles
- Layer toggling: traffic, waste bins, water zones, bus routes, incidents
- Draw and annotate areas (polygons, circles, markers)
- Ward boundary overlay with asset count tooltips
- Export map views as PNG or GeoJSON

### 🔔 Notifications & Alerts
- In-app real-time notification centre (WebSocket push)
- Email notification templates (Jinja2 + SMTP)
- SMS gateway integration hooks (Twilio-compatible)
- Configurable alert rules per department
- Notification digest scheduling

### 📊 Reports & Analytics
- Automated monthly PDF report generation per department
- Interactive chart builder (Recharts)
- Data export to CSV / Excel
- Scheduled report delivery via email
- KPI benchmarking against previous periods

### ⚙️ Platform Operations
- Admin console: user management, role assignment, audit logs
- System health dashboard (CPU, memory, DB connections)
- Feature flag management
- API rate-limit configuration
- Database backup trigger and restore status

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                             │
│   React 18 + TypeScript + Vite  │  Leaflet.js GIS  │  Recharts │
│   Tailwind CSS + shadcn/ui       │  Zustand Store   │  React Query│
└───────────────────────────┬─────────────────────────────────────┘
                            │  HTTPS / WebSocket
┌───────────────────────────▼─────────────────────────────────────┐
│                        API GATEWAY                              │
│              FastAPI 0.111  (Uvicorn ASGI)                      │
│   /api/v1/auth  /api/v1/traffic  /api/v1/waste  /api/v1/water   │
│   /api/v1/energy  /api/v1/env  /api/v1/transport  /api/v1/emerg │
│   /api/v1/citizens  /api/v1/ai  /api/v1/reports  /api/v1/admin  │
└────┬──────────────┬──────────────┬──────────────┬───────────────┘
     │              │              │              │
┌────▼────┐  ┌──────▼──────┐ ┌────▼────┐  ┌─────▼─────┐
│ Service │  │  AI / ML    │ │ GIS     │  │  Notif.   │
│  Layer  │  │  Engine     │ │ Engine  │  │  Engine   │
│(Domain  │  │(scikit-learn│ │(Shapely │  │(WS+Email) │
│ modules)│  │ pandas/     │ │ GeoPandas│  │           │
└────┬────┘  │ Prophet)    │ └────┬────┘  └─────┬─────┘
     │       └──────┬──────┘      │              │
┌────▼───────────────▼────────────▼──────────────▼───────────────┐
│                      DATA LAYER                                 │
│   PostgreSQL 16 (primary)    │    Redis 7 (cache + WS sessions) │
│   SQLAlchemy 2.0 ORM         │    Celery (background tasks)     │
│   Alembic migrations         │    MinIO / S3 (file storage)     │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🛠️ Technology Stack

### Frontend
| Technology | Version | Purpose |
|------------|---------|---------|
| React | 18.3 | UI framework |
| TypeScript | 5.4 | Type safety |
| Vite | 5.x | Build tool / dev server |
| Tailwind CSS | 3.4 | Utility-first styling |
| shadcn/ui | latest | Component library |
| React Query | 5.x | Server state management |
| Zustand | 4.x | Client state management |
| Leaflet.js | 1.9 | Interactive GIS maps |
| Recharts | 2.x | Data visualisation |
| React Hook Form | 7.x | Form management |
| Zod | 3.x | Schema validation |
| Axios | 1.x | HTTP client |

### Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.11+ | Runtime |
| FastAPI | 0.111 | Web framework |
| SQLAlchemy | 2.0 | ORM |
| Alembic | 1.13 | DB migrations |
| Pydantic | 2.x | Data validation |
| PostgreSQL | 16 | Primary database |
| Redis | 7 | Caching & WebSocket pub/sub |
| Celery | 5.x | Background task queue |
| Uvicorn | 0.29 | ASGI server |
| passlib / bcrypt | latest | Password hashing |
| python-jose | latest | JWT tokens |

### AI / ML
| Technology | Version | Purpose |
|------------|---------|---------|
| scikit-learn | 1.4 | Classification, regression, anomaly detection |
| pandas | 2.x | Data manipulation |
| NumPy | 1.26 | Numerical computation |
| Prophet | 1.1 | Time-series forecasting |
| Matplotlib / Seaborn | latest | Model diagnostics |
| Joblib | latest | Model serialisation |

### Infrastructure
| Technology | Purpose |
|------------|---------|
| Docker & Docker Compose | Containerisation |
| Nginx | Reverse proxy / static serving |
| GitHub Actions | CI/CD pipeline |
| MinIO | S3-compatible object storage |

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

| Tool | Minimum Version | Check |
|------|----------------|-------|
| Python | 3.11 | `python --version` |
| Node.js | 18.0 | `node --version` |
| npm | 9.0 | `npm --version` |
| PostgreSQL | 14+ | `psql --version` |
| Redis | 6+ | `redis-cli --version` |
| Git | 2.x | `git --version` |
| Docker (optional) | 24+ | `docker --version` |
| Docker Compose (optional) | 2.x | `docker compose version` |

---

## ⚡ Quick Start (5 Commands)

```bash
# 1. Clone and enter the project
git clone https://github.com/smartcity/ai-platform.git && cd SmartCity-AI-Management-Platform

# 2. Bootstrap backend (creates venv, installs deps, runs migrations, seeds DB)
cd backend && python -m venv .venv && .venv\Scripts\activate && pip install -r requirements.txt && alembic upgrade head && python scripts/seed_demo.py

# 3. Start the backend API server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 4. Install and start the frontend (new terminal)
cd frontend && npm install && npm run dev

# 5. Open the app
start http://localhost:5173
```

Login with `admin` / `admin123` to explore all features.

---

## 🔧 Detailed Installation

### 1. Clone the Repository

```bash
git clone https://github.com/smartcity/ai-platform.git
cd SmartCity-AI-Management-Platform
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create Python virtual environment
python -m venv .venv

# Activate the virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install all Python dependencies
pip install -r requirements.txt

# Copy the example environment file
copy .env.example .env         # Windows
# cp .env.example .env         # macOS/Linux

# Edit .env with your local database credentials (see Environment Variables section)
# Then run database migrations
alembic upgrade head

# Seed the database with demo data and AI model fixtures
python scripts/seed_demo.py

# (Optional) Train AI models on seeded data
python scripts/train_models.py
```

### 3. Frontend Setup

```bash
# Open a new terminal, navigate to frontend directory
cd frontend

# Install Node dependencies
npm install

# Copy the example environment file
copy .env.example .env.local   # Windows
# cp .env.example .env.local   # macOS/Linux

# Edit .env.local if your backend is not on localhost:8000
```

### 4. Start Development Servers

**Terminal 1 — Backend:**
```bash
cd backend
.venv\Scripts\activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 — Frontend:**
```bash
cd frontend
npm run dev
```

**Terminal 3 — Celery Worker (for background tasks):**
```bash
cd backend
.venv\Scripts\activate
celery -A app.workers.celery_app worker --loglevel=info
```

**Terminal 4 — Celery Beat (for scheduled tasks):**
```bash
cd backend
.venv\Scripts\activate
celery -A app.workers.celery_app beat --loglevel=info
```

Open **http://localhost:5173** in your browser.

---

## 🌐 Environment Variables

### Backend (`backend/.env`)

```dotenv
# ─── Application ───────────────────────────────────────────────
APP_ENV=development                  # development | staging | production
APP_SECRET_KEY=CHANGE_ME_BEFORE_PROD # Used for JWT signing — must be 32+ random chars
APP_NAME="SmartCity AI Platform"
APP_VERSION=0.1.0
DEBUG=true                           # Set false in production

# ─── Database ──────────────────────────────────────────────────
DATABASE_URL=postgresql+asyncpg://smartcity:password@localhost:5432/smartcitydb
DATABASE_POOL_SIZE=10
DATABASE_MAX_OVERFLOW=20

# ─── Redis ─────────────────────────────────────────────────────
REDIS_URL=redis://localhost:6379/0

# ─── JWT Configuration ─────────────────────────────────────────
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30
JWT_REFRESH_TOKEN_EXPIRE_DAYS=7
JWT_ALGORITHM=HS256

# ─── CORS ──────────────────────────────────────────────────────
CORS_ORIGINS=http://localhost:5173,http://localhost:3000

# ─── File Storage ──────────────────────────────────────────────
STORAGE_BACKEND=local                # local | s3 | minio
STORAGE_LOCAL_PATH=./uploads
AWS_S3_BUCKET=
AWS_REGION=
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
MINIO_ENDPOINT=http://localhost:9000
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin

# ─── Email / SMTP ──────────────────────────────────────────────
SMTP_HOST=localhost
SMTP_PORT=1025
SMTP_USER=
SMTP_PASSWORD=
SMTP_FROM=no-reply@smartcity.local
SMTP_TLS=false

# ─── SMS (Twilio-compatible) ───────────────────────────────────
SMS_ENABLED=false
SMS_ACCOUNT_SID=
SMS_AUTH_TOKEN=
SMS_FROM_NUMBER=

# ─── AI / ML ───────────────────────────────────────────────────
ML_MODEL_DIR=./ml_models
ML_RETRAIN_INTERVAL_HOURS=24

# ─── Celery ────────────────────────────────────────────────────
CELERY_BROKER_URL=redis://localhost:6379/1
CELERY_RESULT_BACKEND=redis://localhost:6379/2

# ─── Logging ───────────────────────────────────────────────────
LOG_LEVEL=DEBUG
LOG_FORMAT=json                      # json | plain
```

### Frontend (`frontend/.env.local`)

```dotenv
VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_WS_BASE_URL=ws://localhost:8000/ws
VITE_APP_NAME="SmartCity AI Platform"
VITE_MAP_TILE_URL=https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png
VITE_SENTRY_DSN=                     # Optional: Sentry error tracking
```

---

## 🗄️ Database Setup & Migrations

### Creating the Database

```sql
-- Connect to PostgreSQL as superuser
psql -U postgres

-- Create user and database
CREATE USER smartcity WITH PASSWORD 'password';
CREATE DATABASE smartcitydb OWNER smartcity;
GRANT ALL PRIVILEGES ON DATABASE smartcitydb TO smartcity;

-- Enable PostGIS extension (optional, for advanced GIS queries)
\c smartcitydb
CREATE EXTENSION IF NOT EXISTS postgis;
\q
```

### Running Migrations

```bash
# Apply all pending migrations
alembic upgrade head

# Check current migration status
alembic current

# View migration history
alembic history --verbose

# Create a new migration (after model changes)
alembic revision --autogenerate -m "describe your change"

# Roll back one migration
alembic downgrade -1

# Roll back to a specific revision
alembic downgrade <revision_id>
```

### Database Schema Overview

```
users              → accounts, roles, sessions
departments        → city departments and sub-units
grievances         → citizen service requests + status history
traffic_incidents  → road events, congestion records
waste_bins         → IoT bin data + collection schedules
water_zones        → pressure/flow readings + alerts
energy_wards       → consumption data + outage records
env_sensors        → AQI, noise, temperature readings
transport_routes   → bus/metro routes, schedules, trips
emergency_incidents→ multi-department incident board
notifications      → in-app and email notification queue
reports            → generated report metadata + storage refs
audit_logs         → immutable action trail for compliance
```

---

## 👥 Demo Accounts

| Role | Username | Password | Access Level |
|------|----------|----------|--------------|
| **Super Admin** | `admin` | `admin123` | Full platform access, user management, all departments |
| **City Officer** | `officer` | `officer123` | Department dashboards, incident management, reports |
| **Citizen** | `citizen` | `citizen123` | Submit/track grievances, view public notices, notifications |

> **⚠️ Warning:** Change all demo passwords immediately before any internet-facing deployment.

### Additional Seeded Users

The seed script (`scripts/seed_demo.py`) also creates:
- `traffic_officer` / `officer123` — Traffic department access only
- `waste_officer` / `officer123` — Waste management access only
- `water_officer` / `officer123` — Water supply access only
- `energy_officer` / `officer123` — Energy management access only
- `emergency_coord` / `officer123` — Emergency services coordinator

---

## 💻 Local Development Workflow

### Code Structure

```
SmartCity-AI-Management-Platform/
├── backend/
│   ├── app/
│   │   ├── main.py               # FastAPI app entrypoint
│   │   ├── core/                 # Config, security, dependencies
│   │   ├── models/               # SQLAlchemy ORM models
│   │   ├── schemas/              # Pydantic request/response schemas
│   │   ├── routers/              # FastAPI route handlers (one per domain)
│   │   ├── services/             # Business logic layer
│   │   ├── repositories/         # Data access layer (DB queries)
│   │   ├── ml/                   # AI/ML models and training scripts
│   │   ├── workers/              # Celery tasks
│   │   ├── notifications/        # Email + WebSocket notification engine
│   │   └── utils/                # Helpers, formatters, validators
│   ├── alembic/                  # Database migration scripts
│   ├── tests/                    # Pytest test suite
│   ├── scripts/                  # Seed, train, backup scripts
│   ├── ml_models/                # Serialised .joblib model files
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── main.tsx              # React entrypoint
│   │   ├── App.tsx               # Router setup
│   │   ├── pages/                # One folder per domain (traffic, waste, …)
│   │   ├── components/           # Shared UI components
│   │   ├── features/             # Feature-sliced state + hooks
│   │   ├── api/                  # Axios API clients (generated from OpenAPI)
│   │   ├── hooks/                # Custom React hooks
│   │   ├── store/                # Zustand global stores
│   │   ├── types/                # TypeScript interfaces
│   │   └── utils/                # Formatting, validation helpers
│   ├── public/
│   ├── index.html
│   ├── vite.config.ts
│   ├── tailwind.config.ts
│   ├── tsconfig.json
│   └── .env.example
├── docker-compose.yml
├── docker-compose.override.yml
├── nginx/
│   └── nginx.conf
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── deploy.yml
├── docs/                         # Additional documentation
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
└── CHANGELOG.md
```

### Development Tips

```bash
# Backend: auto-reload on file changes
uvicorn app.main:app --reload

# Frontend: hot module replacement active by default with Vite
npm run dev

# Lint and format backend code
black app/ tests/
isort app/ tests/
ruff check app/

# Lint and format frontend code
npm run lint
npm run format

# Type-check frontend
npm run type-check

# Generate TypeScript API client from OpenAPI spec
npm run generate-api

# Watch and rebuild Tailwind CSS (if not using Vite plugin)
npx tailwindcss -i ./src/index.css -o ./dist/output.css --watch
```

---

## 🐳 Docker Compose Setup

The project ships with a complete `docker-compose.yml` for one-command startup.

```bash
# Start all services (API, frontend, DB, Redis, Celery, MinIO)
docker compose up --build

# Start in detached (background) mode
docker compose up -d --build

# View logs for a specific service
docker compose logs -f backend

# Stop all services
docker compose down

# Destroy all containers AND volumes (wipes database!)
docker compose down -v

# Rebuild a single service
docker compose up --build backend
```

### Services Started by Docker Compose

| Service | Port | Description |
|---------|------|-------------|
| `frontend` | 5173 | Vite React dev server (or Nginx in prod profile) |
| `backend` | 8000 | FastAPI + Uvicorn |
| `db` | 5432 | PostgreSQL 16 |
| `redis` | 6379 | Redis 7 |
| `celery_worker` | — | Background task processor |
| `celery_beat` | — | Scheduled task trigger |
| `minio` | 9000 / 9001 | S3-compatible storage + admin UI |
| `mailhog` | 1025 / 8025 | Local SMTP server + web UI |

---

## 📖 API Documentation

Once the backend is running, interactive API documentation is available at:

| URL | Format |
|-----|--------|
| **http://localhost:8000/docs** | Swagger UI (interactive, try-it-out) |
| **http://localhost:8000/redoc** | ReDoc (clean, read-only) |
| **http://localhost:8000/openapi.json** | Raw OpenAPI 3.0 JSON spec |

### API Versioning

All endpoints are prefixed with `/api/v1/`. Major breaking changes will introduce `/api/v2/`.

### Authentication Flow

```bash
# 1. Obtain access token
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'

# Response: {"access_token": "eyJ...", "refresh_token": "eyJ...", "token_type": "bearer"}

# 2. Use token in subsequent requests
curl http://localhost:8000/api/v1/traffic/incidents \
  -H "Authorization: Bearer eyJ..."

# 3. Refresh token
curl -X POST http://localhost:8000/api/v1/auth/refresh \
  -H "Content-Type: application/json" \
  -d '{"refresh_token": "eyJ..."}'
```

### Key Endpoint Groups

```
POST   /api/v1/auth/login
POST   /api/v1/auth/logout
POST   /api/v1/auth/refresh

GET    /api/v1/traffic/incidents
POST   /api/v1/traffic/incidents
GET    /api/v1/traffic/heatmap

GET    /api/v1/waste/bins
PATCH  /api/v1/waste/bins/{id}/status
GET    /api/v1/waste/routes/optimised

GET    /api/v1/water/zones
GET    /api/v1/water/anomalies

GET    /api/v1/energy/consumption
GET    /api/v1/energy/forecast

GET    /api/v1/environment/aqi
GET    /api/v1/environment/sensors

GET    /api/v1/transport/routes
GET    /api/v1/transport/vehicles/live

POST   /api/v1/emergency/incidents
GET    /api/v1/emergency/incidents/{id}

POST   /api/v1/citizens/grievances
GET    /api/v1/citizens/grievances/{id}

GET    /api/v1/ai/predictions/{domain}
GET    /api/v1/ai/anomalies

GET    /api/v1/reports/generate/{type}
GET    /api/v1/reports/history

GET    /api/v1/admin/users
POST   /api/v1/admin/users
PATCH  /api/v1/admin/users/{id}/role
```

---

## 🧪 Running Tests

### Backend Tests (Pytest)

```bash
cd backend

# Run full test suite
pytest

# Run with verbose output
pytest -v

# Run a specific test file
pytest tests/test_traffic.py -v

# Run tests matching a keyword
pytest -k "test_anomaly" -v

# Run with coverage report
pytest --cov=app --cov-report=html --cov-report=term-missing

# Open HTML coverage report
start htmlcov/index.html     # Windows
# open htmlcov/index.html    # macOS

# Run only unit tests (exclude integration)
pytest -m unit

# Run only integration tests (requires running DB + Redis)
pytest -m integration

# Run tests in parallel (install pytest-xdist)
pytest -n auto
```

### Frontend Tests (Vitest)

```bash
cd frontend

# Run unit tests
npm test

# Run in watch mode
npm run test:watch

# Run with UI
npm run test:ui

# Generate coverage report
npm run test:coverage

# Run end-to-end tests (Playwright)
npm run test:e2e

# Run e2e tests with browser visible
npm run test:e2e:headed
```

---

## 🤖 AI Model Training

The platform includes several ML models that can be retrained on updated data.

### Available Models

| Model | Domain | Algorithm | Script |
|-------|--------|-----------|--------|
| Traffic Congestion Forecast | Traffic | Prophet + ARIMA | `train_traffic.py` |
| Anomaly Detector | Water, Energy, Environment | Isolation Forest | `train_anomaly.py` |
| Waste Route Optimiser | Waste | Genetic Algorithm + VRP | `train_routes.py` |
| Energy Demand Forecast | Energy | Gradient Boosting | `train_energy.py` |
| Incident Severity Classifier | Emergency | Random Forest | `train_incidents.py` |
| Predictive Maintenance Scorer | All | XGBoost | `train_maintenance.py` |

### Training Commands

```bash
cd backend

# Train all models sequentially
python scripts/train_models.py --all

# Train a specific model
python scripts/train_models.py --model traffic
python scripts/train_models.py --model anomaly
python scripts/train_models.py --model energy

# Evaluate model performance (generates metrics report)
python scripts/evaluate_models.py

# Schedule retraining via Celery (runs in background)
python scripts/schedule_training.py --interval 24h
```

### Model Output

Trained models are serialised to `backend/ml_models/`:
```
ml_models/
├── traffic_forecast_v1.joblib
├── anomaly_detector_v1.joblib
├── energy_forecast_v1.joblib
├── incident_classifier_v1.joblib
├── maintenance_scorer_v1.joblib
└── model_registry.json           # Version metadata and performance metrics
```

---

## 🚀 Deployment Guide

### Production Checklist

- [ ] Set `APP_ENV=production` and `DEBUG=false`
- [ ] Generate a strong `APP_SECRET_KEY` (`python -c "import secrets; print(secrets.token_hex(32))"`)
- [ ] Change all demo account passwords
- [ ] Configure a production PostgreSQL instance with SSL
- [ ] Configure Redis with a password (`requirepass`)
- [ ] Set up TLS/HTTPS via Nginx + Let's Encrypt
- [ ] Configure a real SMTP provider
- [ ] Set up S3 or MinIO with proper bucket policies
- [ ] Enable database backups
- [ ] Configure log aggregation (e.g., Loki, CloudWatch)
- [ ] Set up error tracking (e.g., Sentry)
- [ ] Run `alembic upgrade head` on the production DB
- [ ] Configure firewall rules (only ports 80/443 public)

### Docker Production Build

```bash
# Build production images
docker compose -f docker-compose.yml -f docker-compose.prod.yml build

# Start production stack
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d

# View logs
docker compose logs -f --tail=100
```

### Manual Server Deployment (Ubuntu/Debian)

```bash
# Install system dependencies
sudo apt update && sudo apt install -y python3.11 python3.11-venv nodejs npm postgresql redis-server nginx

# Clone and setup
git clone https://github.com/smartcity/ai-platform.git /opt/smartcity
cd /opt/smartcity

# Backend
cd backend && python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt --no-dev
alembic upgrade head

# Frontend build
cd ../frontend && npm ci && npm run build
# Output: frontend/dist/

# Configure Nginx to serve dist/ and proxy /api/ to Uvicorn
# See nginx/nginx.conf for reference configuration

# Start backend with Gunicorn + Uvicorn workers
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000

# Or use the provided systemd service
sudo cp deploy/smartcity-backend.service /etc/systemd/system/
sudo systemctl enable --now smartcity-backend
```

### CI/CD Pipeline

The included `.github/workflows/ci.yml` runs on every push:
1. Lint (ruff, black, eslint)
2. Type-check (mypy, tsc)
3. Unit tests (pytest, vitest)
4. Build Docker images
5. Push to registry on `main` branch

---

## 🔧 Troubleshooting

### Backend Won't Start

```bash
# Check if port 8000 is in use
netstat -ano | findstr :8000         # Windows
lsof -i :8000                        # macOS/Linux

# Check database connection
python -c "from app.core.database import engine; print('DB OK')"

# Check Redis connection
redis-cli ping     # Should return PONG

# Validate .env file
python -c "from app.core.config import settings; print(settings.DATABASE_URL)"
```

### Database Migration Errors

```bash
# If Alembic complains about existing tables
alembic stamp head      # Mark current state as head without running migrations

# If you get "Target database is not up to date"
alembic upgrade head

# If a migration fails halfway, check and fix the script, then
alembic downgrade -1
alembic upgrade head
```

### Frontend Can't Connect to Backend

```bash
# Verify CORS — backend .env must include frontend origin
CORS_ORIGINS=http://localhost:5173

# Verify frontend .env.local
VITE_API_BASE_URL=http://localhost:8000/api/v1

# Check browser Network tab for the actual error (CORS, 401, 404, etc.)
```

### WebSocket Connection Issues

```bash
# Ensure Redis is running (required for WS pub/sub)
redis-cli ping

# Check WS URL in frontend .env.local
VITE_WS_BASE_URL=ws://localhost:8000/ws

# Test WebSocket directly
python -c "import asyncio, websockets; asyncio.run(websockets.connect('ws://localhost:8000/ws/test'))"
```

### Docker Compose Issues

```bash
# Rebuild without cache
docker compose build --no-cache

# Remove orphan containers
docker compose up --remove-orphans

# Check individual container logs
docker compose logs db
docker compose logs backend

# Inspect container environment
docker compose exec backend env | grep DATABASE
```

### Celery Tasks Not Running

```bash
# Verify Celery worker is connected
celery -A app.workers.celery_app inspect active

# Check task registration
celery -A app.workers.celery_app inspect registered

# Send a test task
python -c "from app.workers.tasks import health_check; health_check.delay()"
```

---

## 🔒 Security Considerations

- **JWT Tokens:** Access tokens expire in 30 minutes by default. Refresh tokens are rotated on use.
- **Password Hashing:** All passwords are hashed with bcrypt (cost factor 12).
- **SQL Injection:** All database queries use SQLAlchemy ORM with parameterised statements.
- **CORS:** Only explicitly listed origins are allowed; wildcard `*` is disabled in production.
- **Rate Limiting:** API endpoints are rate-limited per IP via `slowapi`.
- **File Uploads:** Uploaded files are validated for type and size; stored outside the web root.
- **Secrets:** Never commit `.env` files. Use environment variables or a secrets manager in production.
- **Dependency Scanning:** Run `pip audit` and `npm audit` regularly.
- **HTTPS:** Always deploy behind TLS in production. The included Nginx config enforces HTTPS.
- **Audit Logging:** All state-changing operations are written to an immutable `audit_logs` table.

See [SECURITY.md](SECURITY.md) for our vulnerability disclosure policy.

---

## ⚠️ Known Limitations

| Limitation | Details |
|------------|---------|
| **No live sensor feeds** | Demo data is generated by seed scripts. Real IoT integration requires MQTT/Kafka adapters (stubs provided). |
| **Offline map tiles** | The demo uses OpenStreetMap tiles (requires internet). For offline/air-gapped deployment, configure a local tile server. |
| **Mock vehicle tracking** | Transport vehicle locations are simulated; real GPS tracker integration is an extension point. |
| **Single-region** | No multi-region database replication in the base setup. |
| **Email in dev** | Uses MailHog (local SMTP catcher) — no real emails sent unless configured. |
| **LLM features** | Natural language insights require an OpenAI/Gemini API key not included in the demo. |
| **~10k LOC target** | Platform is scoped for a portfolio/academic demonstration at approximately 10,000 lines of production code. |

---

## 🤝 Contributing

We welcome contributions! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for our full contribution guide, coding standards, and PR process.

**Quick workflow:**
1. Fork the repository
2. Create a feature branch: `git checkout -b feat/your-feature`
3. Commit using Conventional Commits: `git commit -m "feat(traffic): add congestion heatmap API"`
4. Push and open a Pull Request against `main`
5. Ensure all CI checks pass before requesting review

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgements

- [FastAPI](https://fastapi.tiangolo.com/) for the elegant Python API framework
- [shadcn/ui](https://ui.shadcn.com/) for the accessible React component library
- [Leaflet.js](https://leafletjs.com/) for the open-source mapping library
- [OpenStreetMap](https://www.openstreetmap.org/) contributors for map tile data
- [scikit-learn](https://scikit-learn.org/) for the ML toolkit

---

<div align="center">
  <strong>Built with ❤️ for smarter, more liveable cities.</strong><br/>
  <sub>SmartCity AI Management Platform © 2025 — MIT License</sub>
</div>
