from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from database import get_db
import models
import schemas

router = APIRouter(prefix="/sessions", tags=["sessions"])


@router.get("/{session_id}", response_model=schemas.Session)
async def get_session(session_id: int, db: AsyncSession = Depends(get_db)):
    """
    Get details for a specific session.
    """
    result = await db.execute(
        select(models.Session).where(models.Session.id == session_id)
    )
    session = result.scalar_one_or_none()
    
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    return session


@router.get("/{session_id}/weather", response_model=List[schemas.WeatherSample])
async def get_session_weather(session_id: int, db: AsyncSession = Depends(get_db)):
    """
    Get weather data for a specific session.
    This will be implemented in Phase 4 to fetch live data from FastF1.
    For now, it returns stored weather samples from the database.
    """
    # Check if session exists
    session_result = await db.execute(
        select(models.Session).where(models.Session.id == session_id)
    )
    session = session_result.scalar_one_or_none()
    
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    # Get weather samples
    result = await db.execute(
        select(models.WeatherSample)
        .where(models.WeatherSample.session_id == session_id)
        .order_by(models.WeatherSample.sample_date)
    )
    weather_samples = result.scalars().all()
    
    return weather_samples
