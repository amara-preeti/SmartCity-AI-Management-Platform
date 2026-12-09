"""Health check endpoints."""
import logging
from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("")
async def health_check():
    """Basic liveness check."""
    return {"status": "ok", "service": "SmartCity API"}


@router.get("/ready")
async def readiness_check(db: AsyncSession = Depends(get_db)):
    """Readiness check — verifies DB connectivity and returns 503 when degraded."""
    try:
        await db.execute(text("SELECT 1"))
        db_status = "ok"
    except Exception:
        logger.exception("Database readiness check failed")
        db_status = "unavailable"

    all_ok = db_status == "ok"
    payload = {
        "status": "ready" if all_ok else "not_ready",
        "checks": {"database": db_status},
    }
    if not all_ok:
        return JSONResponse(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, content=payload)
    return payload
