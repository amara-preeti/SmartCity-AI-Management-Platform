# Architecture Documentation

## SmartCity AI Management Platform — System Architecture

## Overview

The SmartCity AI Management Platform is a modular, microservice-oriented full-stack application. It uses a layered architecture pattern that separates concerns into presentation, application logic, domain logic, and data access layers.

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      Client Tier                                 │
│  ┌─────────────────┐  ┌─────────────┐  ┌──────────────────┐    │
│  │  React/TypeScript│  │  Mobile App │  │  External Systems│    │
│  │  Web Frontend   │  │  (Future)   │  │  & Integrations  │    │
│  └────────┬────────┘  └──────┬──────┘  └───────┬──────────┘    │
└───────────┼──────────────────┼─────────────────┼───────────────┘
            │                  │                  │
            ▼                  ▼                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                      API Gateway / Nginx                         │
│           (Rate Limiting, SSL Termination, Load Balancing)       │
└─────────────────────────┬───────────────────────────────────────┘
                          │
            ┌─────────────┴──────────────┐
            ▼                            ▼
┌───────────────────────┐  ┌─────────────────────────────────────┐
│   FastAPI Backend     │  │        AI Services (FastAPI)         │
│   (Primary API)       │  │  ┌─────────────┐ ┌───────────────┐  │
│  ┌─────────────────┐  │  │  │Traffic      │ │Anomaly        │  │
│  │ Auth/Users      │  │  │  │Forecaster   │ │Detector       │  │
│  │ Complaints      │  │  │  └─────────────┘ └───────────────┘  │
│  │ Traffic         │  │  │  ┌─────────────┐ ┌───────────────┐  │
│  │ Waste           │  │  │  │Complaint    │ │Waste Route    │  │
│  │ Water           │  │  │  │Classifier   │ │Optimizer      │  │
│  │ Energy          │  │  │  └─────────────┘ └───────────────┘  │
│  │ Environment     │  │  │  ┌─────────────┐                    │
│  │ Transport       │  │  │  │Energy       │                    │
│  │ Incidents       │  │  │  │Forecaster   │                    │
│  │ Notifications   │  │  │  └─────────────┘                    │
│  │ Reports         │  │  └─────────────────────────────────────┘
│  └─────────────────┘  │
└──────────┬────────────┘
           │
    ┌──────┴──────────────┐
    ▼                     ▼
┌──────────┐      ┌──────────────┐
│PostgreSQL│      │    Redis     │
│Database  │      │  (Cache +    │
│(Primary  │      │   Sessions + │
│  Store)  │      │   Rate Limit)│
└──────────┘      └──────────────┘
```

## Module Architecture

### Authentication & Authorization

```
Request → JWT Middleware → Route Handler → Service → Repository → Database
                ↓
         Token Validation
                ↓
         Role/Permission Check
                ↓
         Audit Log (async)
```

**Roles:**
- `SUPER_ADMIN` — Full platform access
- `ADMIN` — City administration dashboard
- `DEPARTMENT_HEAD` — Department-specific management
- `OFFICER` — Operational tasks, complaint handling
- `CITIZEN` — Self-service, complaint submission
- `EMERGENCY` — Incident response access

### Data Flow: Complaint Lifecycle

```
Citizen submits complaint
        ↓
Input validation (Pydantic)
        ↓
AI classifier suggests category
        ↓
Saved to database
        ↓
Notification sent to assigned department
        ↓
Officer reviews & updates status
        ↓
Citizen notified of update
        ↓
Complaint resolved → Citizen rates service
        ↓
Audit log entry created
```

### Sensor Data Ingestion

```
Sensor / CSV Import
        ↓
Data Validation (Pydantic schema)
        ↓
Stored in sensor_readings table
        ↓
Anomaly Detection (AI service)
        ↓
Alert generated if threshold exceeded
        ↓
Notification dispatched
        ↓
Aggregated for dashboard
```

## Database Architecture

### Schema Overview

The platform uses PostgreSQL with the following database design principles:
- **Normalized schema** — 3NF throughout, denormalized only for performance where needed
- **Soft deletes** — `deleted_at` timestamps instead of hard deletes for audit trails
- **Timestamps** — All tables have `created_at` and `updated_at`
- **UUID primary keys** — Used for external-facing IDs to prevent enumeration
- **Indexes** — On all foreign keys, frequently filtered columns, and timestamp columns

### Key Tables and Relationships

```
users (id, email, full_name, hashed_password, role, department_id, is_active)
  ├── user_roles (user_id, role_id)
  ├── complaints (id, citizen_id, category, status, assigned_officer_id, department_id)
  │     ├── complaint_comments (complaint_id, user_id, content)
  │     └── complaint_attachments (complaint_id, file_path, file_type)
  ├── incidents (id, created_by_id, assigned_team_id, severity, status)
  │     ├── incident_assignments (incident_id, user_id, role)
  │     └── incident_updates (incident_id, user_id, content, status_change)
  └── notifications (user_id, type, title, message, is_read)

departments (id, name, code, head_id)
  └── users (department_id)

infrastructure_assets (id, type, name, location, status, department_id)
  ├── waste_bins (asset_id, capacity_liters, fill_level_percent, last_emptied)
  ├── water_meters (asset_id, meter_type, installation_date)
  └── energy_meters (asset_id, meter_type, building_id)

sensor_readings (id, sensor_id, reading_value, unit, recorded_at)
  ├── water_readings (meter_id, consumption_liters, quality_score)
  ├── energy_readings (meter_id, consumption_kwh, demand_kw)
  ├── traffic_observations (location, vehicle_count, speed_kmh, congestion_level)
  └── air_quality_readings (sensor_id, aqi, pm25, pm10, co2, recorded_at)

transport_routes (id, name, code, type)
  ├── transport_stops (route_id, name, sequence, lat, lng)
  └── transport_schedules (route_id, departure_time, arrival_time)

ai_model_metadata (id, model_name, version, metrics, trained_at, is_active)
audit_logs (id, user_id, action, resource, resource_id, changes, ip_address, timestamp)
reports (id, type, parameters, generated_by, file_path, created_at)
```

## Frontend Architecture

### Component Hierarchy

```
App
├── AuthLayout
│   ├── LoginPage
│   ├── RegisterPage
│   └── ForgotPasswordPage
└── Layout
    ├── Sidebar (role-aware navigation)
    ├── Header (user menu, notifications, search)
    └── Pages
        ├── Dashboards (Citizen / Admin / Officer / Emergency)
        ├── Complaints (List / Create / Detail)
        ├── Traffic (Dashboard / Incidents)
        ├── Waste (Dashboard / Bin Map)
        ├── Water (Dashboard)
        ├── Energy (Dashboard)
        ├── Environment (Dashboard)
        ├── Transport (Dashboard)
        ├── Incidents (List / Create / Detail)
        ├── Admin (Users / Departments / Settings / Audit)
        ├── Notifications (Center)
        ├── Reports (Page)
        └── Profile (Page)
```

### State Management

| Layer | Tool | Purpose |
|-------|------|---------|
| Server state | TanStack Query | API data fetching, caching, sync |
| Auth state | Zustand | JWT tokens, current user |
| UI state | Zustand | Sidebar, modals, theme |
| Form state | React Hook Form | Form validation |
| URL state | React Router | Page routing, query params |

### API Communication

All API calls go through a shared Axios instance in `src/services/api.ts` with:
- Base URL from environment variable
- Automatic JWT header injection
- Token refresh on 401 responses
- Consistent error handling
- Request/response logging in development

## AI Services Architecture

### Model Registry

Models are stored as:
```
ai-services/
  model_cache/
    traffic_forecaster/
      v1.0/
        model.joblib
        metadata.json
        scaler.joblib
    anomaly_detector/
      water/v1.0/model.joblib
      energy/v1.0/model.joblib
    complaint_classifier/
      v1.0/
        model.joblib
        vectorizer.joblib
```

### Prediction Pipeline

```
Request → Input Validation → Feature Engineering → Model.predict() → Output Validation → Response
                                                         ↓ (if model missing)
                                                   Fallback / Rule-based Response
```

## Security Architecture

### Authentication Flow

```
POST /auth/login
    ↓
Validate credentials (bcrypt)
    ↓
Issue access token (JWT, 30min) + refresh token (JWT, 7d)
    ↓
Store refresh token hash in Redis
    ↓
Client stores tokens (localStorage for access, httpOnly cookie for refresh)
    ↓
Subsequent requests: Authorization: Bearer <access_token>
    ↓
Middleware validates JWT signature and expiry
    ↓
Extract user ID → Load user from DB (cached in Redis)
    ↓
Check role/permission for endpoint
```

### Rate Limiting

| Endpoint | Limit |
|----------|-------|
| POST /auth/login | 5 req/min per IP |
| POST /auth/register | 3 req/min per IP |
| POST /auth/reset-password | 3 req/min per IP |
| General API | 100 req/min per user |
| File upload | 10 req/min per user |
| Report generation | 5 req/min per user |

## Deployment Architecture

### Development

```
localhost:5173  → Vite Dev Server (React)
localhost:8000  → Uvicorn (FastAPI)
localhost:8001  → Uvicorn (AI Services)
localhost:5432  → PostgreSQL
localhost:6379  → Redis
```

### Docker Compose (Local)

All services run in Docker with bridge networking. Nginx is optional for local dev.

### Production (Recommended)

```
Internet
  ↓
Load Balancer (Cloud LB)
  ↓
Nginx (SSL, proxy, static files)
  ↓
Backend containers (auto-scaled)
  ↓
Managed PostgreSQL (Cloud SQL / RDS)
Managed Redis (ElastiCache / Cloud Memorystore)
```

## Technology Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Frontend framework | React | Industry standard, large ecosystem |
| Build tool | Vite | Fastest dev server, optimal production builds |
| State management | Zustand + TanStack Query | Minimal boilerplate, powerful server state |
| UI styling | Tailwind CSS | Utility-first, consistent design system |
| Backend framework | FastAPI | Modern Python, async support, OpenAPI auto-docs |
| ORM | SQLAlchemy 2.0 | Mature, powerful, async support |
| Database | PostgreSQL | ACID compliant, GIS extensions, production-proven |
| Cache/Sessions | Redis | Fast, TTL support, pub/sub for real-time |
| ML framework | scikit-learn | Stable, well-documented, offline-capable |
| Containerization | Docker | Consistent environments, easy deployment |
| Maps | OpenStreetMap/Leaflet | Free, no API key, offline-capable |
