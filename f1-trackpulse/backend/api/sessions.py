from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from database import get_db
import models
import schemas
import fastf1
import pandas as pd
from fastf1_client import load_session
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




@router.get("/{session_id}/results")
async def get_race_results(session_id: int, db: AsyncSession = Depends(get_db)):
    """
    Get race results for a specific session.
    
    Args:
        session_id: ID of the session (should be a Race session)
        
    Returns:
        List of race results ordered by position
    """
    from sqlalchemy.orm import selectinload
    
    # Get session with event eagerly loaded
    session_result = await db.execute(
        select(models.Session)
        .options(selectinload(models.Session.event))
        .where(models.Session.id == session_id)
    )
    session = session_result.scalar_one_or_none()
    
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    # Access event data through the relationship
    event = session.event
    year = event.year
    event_name = event.event_name
    session_name = session.session_name
    
    try:
        # Load FastF1 session in executor to avoid blocking
        import asyncio
        loop = asyncio.get_event_loop()
        f1_session = await loop.run_in_executor(
            None,
            load_session,
            year,
            event_name,
            session_name
        )
        
        # Get results from FastF1
        results_df = f1_session.results
        
        if results_df is None or results_df.empty:
            raise HTTPException(
                status_code=404,
                detail=f"No race results available for this session"
            )
        
        # Convert DataFrame to list of dictionaries
        results = []
        
        # Helper function to safely convert to int
        def safe_int(val):
            if pd.isna(val) or val == '' or val is None:
                return None
            try:
                return int(val)
            except (ValueError, TypeError):
                return None
        
        # Helper function to safely convert to float
        def safe_float(val):
            if pd.isna(val) or val == '' or val is None:
                return None
            try:
                return float(val)
            except (ValueError, TypeError):
                return None
        
        for idx, row in results_df.iterrows():
            # Try ClassifiedPosition first, then Position
            position_val = row.get('ClassifiedPosition', row.get('Position', None))
            
            result = {
                'id': int(idx) if idx is not None else 0,
                'session_id': session_id,
                'position': safe_int(position_val),
                'driver_number': safe_int(row.get('DriverNumber', None)),
                'driver_abbreviation': str(row.get('Abbreviation', '')) if pd.notna(row.get('Abbreviation', None)) else '',
                'driver_full_name': str(row.get('FullName', '')) if pd.notna(row.get('FullName', None)) else '',
                'team_name': str(row.get('TeamName', '')) if pd.notna(row.get('TeamName', None)) else '',
                'points': safe_float(row.get('Points', 0)) or 0,
                'status': str(row.get('Status', '')) if pd.notna(row.get('Status', None)) else '',
                'grid_position': safe_int(row.get('GridPosition', None)),
            }
            results.append(result)
        
        return results
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading race results: {str(e)}")





