"""Health check endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

router = APIRouter()


@router.get("")
async def health_check():
    """Basic liveness check."""
    return {"status": "ok", "service": "SmartCity API"}


@router.get("/ready")
async def readiness_check(db: AsyncSession = Depends(get_db)):
    """Readiness check — verifies DB connectivity."""
    try:
        await db.execute(text("SELECT 1"))
        db_status = "ok"
    except Exception as e:
        db_status = f"error: {str(e)}"

    all_ok = db_status == "ok"
    return {
        "status": "ready" if all_ok else "not_ready",
        "checks": {"database": db_status},
    }
