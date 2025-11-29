from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from database import get_db
from models import RaceResult as RaceResultModel
from schemas import RaceResult

router = APIRouter(prefix="/sessions", tags=["race_results"])


@router.get("/{session_id}/results", response_model=List[RaceResult])
async def get_race_results(session_id: int):
    """
    Get race results for a specific session.
    
    Args:
        session_id: ID of the session (should be a Race session)
        
    Returns:
        List of race results ordered by position
    """
    result = fastf1.get_session(session_id)
    results = result.race_results


    try:
        for res in results:
            res.driver_full_name = res.driver.full_name 
            res.team_name = res.team.name
            res.driver_abbreviation = res.driver.abbreviation
            res.driver_number = res.driver.number
            res.points = res.points
        res.status = res.status
        res.grid_position = res.grid_position
        res.position = res.position
        res.session_id = session_id
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))         
    
    return results

