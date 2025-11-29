from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List, Optional
from database import get_db
import models
import schemas

router = APIRouter(prefix="/circuits", tags=["circuits"])


@router.get("/", response_model=List[schemas.Circuit])
async def get_circuits(db: AsyncSession = Depends(get_db)):
    """
    Get all circuits with their coordinates for map display.
    """
    result = await db.execute(select(models.Circuit))
    circuits = result.scalars().all()
    return circuits


@router.get("/{circuit_id}", response_model=schemas.Circuit)
async def get_circuit(circuit_id: int, db: AsyncSession = Depends(get_db)):
    """
    Get details for a specific circuit.
    """
    result = await db.execute(
        select(models.Circuit).where(models.Circuit.id == circuit_id)
    )
    circuit = result.scalar_one_or_none()
    
    if not circuit:
        raise HTTPException(status_code=404, detail="Circuit not found")
    
    return circuit
