from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db

router = APIRouter()


@router.get("/health")
async def health():
    """Liveness check — is the API process up at all."""
    return {"status": "ok"}


@router.get("/health/db")
async def health_db(db: AsyncSession = Depends(get_db)):
    """Readiness check — can we actually reach Postgres."""
    await db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "connected"}
