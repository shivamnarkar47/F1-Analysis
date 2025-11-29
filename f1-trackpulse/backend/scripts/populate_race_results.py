"""
Race results population script for F1 TrackPulse.
This script fetches race results from FastF1 and populates the database.
"""

import asyncio
import sys
from pathlib import Path

# Add parent directory to path to import modules
sys.path.append(str(Path(__file__).parent.parent))

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import fastf1
from database import async_session_maker, init_db
import models
from fastf1_client import load_session, get_race_results

# Enable FastF1 cache
fastf1.Cache.enable_cache('cache')


async def populate_race_results(start_year: int = 2020, end_year: int = 2024):
    """
    Populate the database with race results from FastF1.
    
    Args:
        start_year: Starting year for race data
        end_year: Ending year for race data
    """
    from sqlalchemy.orm import selectinload
    
    async with async_session_maker() as db_session:
        # Get all race sessions from the database with eager loading
        result = await db_session.execute(
            select(models.Session)
            .join(models.Event)
            .options(selectinload(models.Session.event))
            .where(
                models.Session.session_name == 'R',  # Only Race sessions
                models.Event.year >= start_year,
                models.Event.year <= end_year
            )
            .order_by(models.Event.year, models.Event.round)
        )
        race_sessions = result.scalars().all()
        
        print(f"Found {len(race_sessions)} race sessions to process\n")
        
        for db_session_obj in race_sessions:
            # Access event through the loaded relationship
            event = db_session_obj.event
            
            print(f"Processing: {event.year} - {event.event_name}")
            
            # Check if results already exist
            existing_result = await db_session.execute(
                select(models.RaceResult).where(
                    models.RaceResult.session_id == db_session_obj.id
                )
            )
            existing_results = existing_result.scalars().all()
            
            if existing_results:
                print(f"  ⚠️  Results already exist, skipping...")
                continue
            
            try:
                # Load FastF1 session (run in executor to avoid blocking)
                print(f"  Loading FastF1 data...")
                loop = asyncio.get_event_loop()
                f1_session = await loop.run_in_executor(
                    None, 
                    load_session, 
                    event.year, 
                    event.event_name, 
                    'R'
                )
                
                # Get race results (run in executor)
                results = await loop.run_in_executor(
                    None,
                    get_race_results,
                    f1_session
                )
                
                if not results:
                    print(f"  ⚠️  No results found")
                    continue
                
                # Add results to database (filter out null positions)
                added_count = 0
                for result_data in results:
                    # Skip results with null position
                    if result_data['position'] is None:
                        continue
                    
                    race_result = models.RaceResult(
                        session_id=db_session_obj.id,
                        position=result_data['position'],
                        driver_number=result_data['driver_number'],
                        driver_abbreviation=result_data['driver_abbreviation'],
                        driver_full_name=result_data['driver_full_name'],
                        team_name=result_data['team_name'],
                        points=result_data['points'],
                        status=result_data['status'],
                        grid_position=result_data['grid_position']
                    )
                    db_session.add(race_result)
                    added_count += 1
                
                await db_session.commit()
                print(f"  ✓ Added {added_count} race results")
                
            except Exception as e:
                print(f"  ✗ Error: {str(e)[:150]}")
                await db_session.rollback()
                continue




async def main():
    """Main function to populate race results."""
    print("Initializing database...")
    await init_db()
    print("✓ Database initialized\n")
    
    print("Populating race results...")
    await populate_race_results(start_year=2020, end_year=2024)
    
    print("\n✓ Race results population complete!")


if __name__ == "__main__":
    asyncio.run(main())
