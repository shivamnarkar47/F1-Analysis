"""
Database population script for F1 TrackPulse.
This script fetches F1 circuit and event data from FastF1 and populates the PostgreSQL database.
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

# Enable FastF1 cache
fastf1.Cache.enable_cache('cache')

# Circuit coordinates (FastF1 doesn't provide these, so we'll hardcode them)
# Keys match the 'Location' field from FastF1's event schedule
CIRCUIT_COORDINATES = {
    'Sakhir': {'lat': 26.0325, 'lng': 50.5106},
    'Jeddah': {'lat': 21.6319, 'lng': 39.1044},
    'Melbourne': {'lat': -37.8497, 'lng': 144.9680},
    'Suzuka': {'lat': 34.8431, 'lng': 136.5408},
    'Shanghai': {'lat': 31.3389, 'lng': 121.2200},
    'Miami': {'lat': 25.9581, 'lng': -80.2389},
    'Imola': {'lat': 44.3439, 'lng': 11.7167},
    'Monaco': {'lat': 43.7347, 'lng': 7.4206},
    'Montréal': {'lat': 45.5000, 'lng': -73.5228},
    'Barcelona': {'lat': 41.5700, 'lng': 2.2611},
    'Spielberg': {'lat': 47.2197, 'lng': 14.7647},
    'Silverstone': {'lat': 52.0786, 'lng': -1.0169},
    'Budapest': {'lat': 47.5789, 'lng': 19.2486},
    'Spa-Francorchamps': {'lat': 50.4372, 'lng': 5.9714},
    'Zandvoort': {'lat': 52.3888, 'lng': 4.5409},
    'Monza': {'lat': 45.6156, 'lng': 9.2811},
    'Baku': {'lat': 40.3725, 'lng': 49.8533},
    'Marina Bay': {'lat': 1.2914, 'lng': 103.8644},
    'Austin': {'lat': 30.1328, 'lng': -97.6411},
    'Mexico City': {'lat': 19.4042, 'lng': -99.0907},
    'São Paulo': {'lat': -23.7036, 'lng': -46.6997},
    'Las Vegas': {'lat': 36.1147, 'lng': -115.1728},
    'Lusail': {'lat': 25.4900, 'lng': 51.4542},
    'Yas Island': {'lat': 24.4672, 'lng': 54.6031},
}


async def populate_circuits_and_events(start_year: int = 2020, end_year: int = 2024):
    """
    Populate the database with circuits and events from FastF1.
    
    Args:
        start_year: Starting year for event data
        end_year: Ending year for event data
    """
    async with async_session_maker() as session:
        for year in range(start_year, end_year + 1):
            print(f"\nProcessing year {year}...")
            
            try:
                # Get event schedule for the year
                schedule = fastf1.get_event_schedule(year)
                
                for idx, event_data in schedule.iterrows():
                    # Skip testing events
                    if 'Testing' in str(event_data['EventName']):
                        continue
                    
                    location = event_data['Location']
                    country = event_data['Country']
                    event_name = event_data['EventName']
                    official_name = event_data['OfficialEventName']
                    round_number = event_data['RoundNumber']
                    
                    print(f"  Processing: {event_name} ({location})")
                    
                    # Check if circuit exists
                    result = await session.execute(
                        select(models.Circuit).where(models.Circuit.circuit_name == location)
                    )
                    circuit = result.scalar_one_or_none()
                    
                    # Create circuit if it doesn't exist
                    if not circuit:
                        coords = CIRCUIT_COORDINATES.get(location)
                        
                        if coords is None:
                            print(f"    ⚠️  Warning: No coordinates found for circuit '{location}' - skipping")
                            continue
                        
                        circuit = models.Circuit(
                            circuit_name=location,
                            location=location,
                            country=country,
                            lat=coords['lat'],
                            lng=coords['lng']
                        )
                        session.add(circuit)
                        await session.flush()  # Get the circuit ID
                        print(f"    Created circuit: {location} at ({coords['lat']}, {coords['lng']})")
                    
                    # Check if event exists
                    result = await session.execute(
                        select(models.Event).where(
                            models.Event.year == year,
                            models.Event.round == round_number
                        )
                    )
                    event = result.scalar_one_or_none()
                    
                    # Create event if it doesn't exist
                    if not event:
                        event = models.Event(
                            year=year,
                            round=round_number,
                            event_name=event_name,
                            circuit_id=circuit.id,
                            official_event_name=official_name
                        )
                        session.add(event)
                        await session.flush()
                        print(f"    Created event: {event_name}")
                        
                        # Create sessions for this event
                        session_names = ['FP1', 'FP2', 'FP3', 'Q', 'S', 'R']
                        for session_name in session_names:
                            try:
                                # Try to get session info from FastF1
                                f1_session = fastf1.get_session(year, event_name, session_name)
                                
                                db_session = models.Session(
                                    event_id=event.id,
                                    session_name=session_name,
                                    session_date=f1_session.date if hasattr(f1_session, 'date') else None
                                )
                                session.add(db_session)
                                print(f"      Created session: {session_name}")
                            except Exception as e:
                                # Some events don't have all sessions (e.g., Sprint weekends)
                                print(f"      Skipped session {session_name}: {str(e)[:50]}")
                                continue
                
                # Commit after each year
                await session.commit()
                print(f"✓ Completed year {year}")
                
            except Exception as e:
                print(f"✗ Error processing year {year}: {e}")
                await session.rollback()
                continue


async def populate_race_results(start_year: int = 2020, end_year: int = 2024):
    """
    Populate the database with race results from FastF1.
    
    Args:
        start_year: Starting year for race data
        end_year: Ending year for race data
    """
    from sqlalchemy.orm import selectinload
    from fastf1_client import load_session, get_race_results
    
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
        
        print(f"Found {len(race_sessions)} race sessions to process")
        
        for db_session_obj in race_sessions:
            # Access event through the loaded relationship
            event = db_session_obj.event
            
            print(f"  Processing: {event.year} - {event.event_name}")
            
            # Check if results already exist
            existing_result = await db_session.execute(
                select(models.RaceResult).where(
                    models.RaceResult.session_id == db_session_obj.id
                )
            )
            existing_results = existing_result.scalars().all()
            
            if existing_results:
                print(f"    ⚠️  Results already exist, skipping...")
                continue
            
            try:
                # Load FastF1 session (run in executor to avoid blocking)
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
                    print(f"    ⚠️  No results found")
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
                print(f"    ✓ Added {added_count} race results")
                
            except Exception as e:
                print(f"    ✗ Error: {str(e)[:100]}")
                await db_session.rollback()
                continue


async def main():
    """Main function to initialize database and populate data."""
    print("Initializing database...")
    await init_db()
    print("✓ Database initialized")
    
    print("\nPopulating circuits and events...")
    await populate_circuits_and_events(start_year=2020, end_year=2024)
    
    print("\n" + "="*50)
    print("Populating race results...")
    print("="*50)
    await populate_race_results(start_year=2020, end_year=2024)
    
    print("\n✓ Database population complete!")


if __name__ == "__main__":
    asyncio.run(main())

