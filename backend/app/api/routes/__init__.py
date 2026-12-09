"""API router aggregator — collects all route modules."""
from fastapi import APIRouter

from app.api.routes import auth, users, departments, audit_logs, complaints, traffic, waste, water, energy, environment, transport, incidents, notifications, analytics, reports, health

api_router = APIRouter()

api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(departments.router, prefix="/departments", tags=["departments"])
api_router.include_router(complaints.router, prefix="/complaints", tags=["complaints"])
api_router.include_router(traffic.router, prefix="/traffic", tags=["traffic"])
api_router.include_router(waste.router, prefix="/waste", tags=["waste"])
api_router.include_router(water.router, prefix="/water", tags=["water"])
api_router.include_router(energy.router, prefix="/energy", tags=["energy"])
api_router.include_router(environment.router, prefix="/environment", tags=["environment"])
api_router.include_router(transport.router, prefix="/transport", tags=["transport"])
api_router.include_router(incidents.router, prefix="/incidents", tags=["incidents"])
api_router.include_router(notifications.router, prefix="/notifications", tags=["notifications"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
api_router.include_router(reports.router, prefix="/reports", tags=["reports"])
api_router.include_router(audit_logs.router, prefix="/audit-logs", tags=["audit-logs"])
