from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from typing import List, Optional
from database import get_db
import models
import schemas

router = APIRouter(prefix="/events", tags=["events"])


@router.get("/", response_model=List[schemas.EventWithCircuit])
async def get_events(
    year: Optional[int] = Query(None, description="Filter by year"),
    circuit_id: Optional[int] = Query(None, description="Filter by circuit ID"),
    db: AsyncSession = Depends(get_db)
):
    """
    Get all events, optionally filtered by year and/or circuit.
    """
    query = select(models.Event).options(selectinload(models.Event.circuit))
    
    if year:
        query = query.where(models.Event.year == year)
    
    if circuit_id:
        query = query.where(models.Event.circuit_id == circuit_id)
    
    query = query.order_by(models.Event.year.desc(), models.Event.round)
    
    result = await db.execute(query)
    events = result.scalars().all()
    
    return events


@router.get("/{event_id}", response_model=schemas.EventWithCircuit)
async def get_event(event_id: int, db: AsyncSession = Depends(get_db)):
    """
    Get details for a specific event.
    """
    result = await db.execute(
        select(models.Event)
        .options(selectinload(models.Event.circuit))
        .where(models.Event.id == event_id)
    )
    event = result.scalar_one_or_none()
    
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    return event


@router.get("/{event_id}/sessions", response_model=List[schemas.Session])
async def get_event_sessions(event_id: int, db: AsyncSession = Depends(get_db)):
    """
    Get all sessions for a specific event.
    """
    # First check if event exists
    event_result = await db.execute(
        select(models.Event).where(models.Event.id == event_id)
    )
    event = event_result.scalar_one_or_none()
    
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    # Get sessions
    result = await db.execute(
        select(models.Session)
        .where(models.Session.event_id == event_id)
        .order_by(models.Session.session_date)
    )
    sessions = result.scalars().all()
    
    return sessions
