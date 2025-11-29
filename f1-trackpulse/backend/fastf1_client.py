import fastf1
from typing import List, Dict, Any
from datetime import datetime
import pandas as pd

# Enable FastF1 cache to speed up data loading
fastf1.Cache.enable_cache('cache')


def get_session_weather(session: fastf1.core.Session) -> List[Dict[str, Any]]:
    """
    Fetches weather data for a given FastF1 session object.
    
    Args:
        session: A loaded FastF1 session object
        
    Returns:
        List of weather sample dictionaries with sample_date, air_temp, track_temp, humidity
    """
    try:
        # Get weather data from the session
        weather_data = session.weather_data
        
        if weather_data is None or weather_data.empty:
            return []
        
        # Convert to list of dictionaries
        weather_samples = []
        
        for idx, row in weather_data.iterrows():
            sample = {
                'sample_date': row['Time'].isoformat() if pd.notna(row['Time']) else None,
                'air_temp': float(row['AirTemp']) if pd.notna(row['AirTemp']) else None,
                'track_temp': float(row['TrackTemp']) if pd.notna(row['TrackTemp']) else None,
                'humidity': int(row['Humidity']) if pd.notna(row['Humidity']) else None,
            }
            weather_samples.append(sample)
        
        return weather_samples
    
    except Exception as e:
        print(f"Error fetching weather data: {e}")
        return []


def load_session(year: int, event_name: str, session_name: str) -> fastf1.core.Session:
    """
    Load a FastF1 session with weather data.
    
    Args:
        year: Year of the event
        event_name: Name of the event (e.g., 'Monaco', 'Silverstone')
        session_name: Session identifier ('FP1', 'FP2', 'FP3', 'Q', 'S', 'R')
        
    Returns:
        Loaded FastF1 session object
    """
    session = fastf1.get_session(year, event_name, session_name)
    session.load(weather=True, telemetry=False, laps=False)
    return session


def get_event_schedule(year: int) -> pd.DataFrame:
    """
    Get the event schedule for a given year.
    
    Args:
        year: Year to get the schedule for
        
    Returns:
        DataFrame with event schedule information
    """
    return fastf1.get_event_schedule(year)


def get_circuit_info(year: int, event_name: str) -> Dict[str, Any]:
    """
    Get circuit information for a specific event.
    
    Args:
        year: Year of the event
        event_name: Name of the event
        
    Returns:
        Dictionary with circuit information
    """
    try:
        event = fastf1.get_event(year, event_name)
        return {
            'circuit_name': event.Location,
            'country': event.Country,
            'official_name': event.OfficialEventName,
            'event_name': event.EventName,
            'round': event.RoundNumber,
        }
    except Exception as e:
        print(f"Error fetching circuit info: {e}")
        return {}


def get_race_results(session: fastf1.core.Session) -> List[Dict[str, Any]]:
    """
    Fetches race results for a given FastF1 session object.
    
    Args:
        session: A loaded FastF1 session object (should be a Race session)
        
    Returns:
        List of race result dictionaries with position, driver info, team, points, status
    """
    try:
        # Get results from the session
        results = session.results
        
        if results is None or results.empty:
            return []
        
        # Convert to list of dictionaries
        race_results = []
        
        for idx, row in results.iterrows():
            result = {
                'position': int(row['Position']) if pd.notna(row['Position']) else None,
                'driver_number': int(row['DriverNumber']) if pd.notna(row['DriverNumber']) else None,
                'driver_abbreviation': str(row['Abbreviation']) if pd.notna(row['Abbreviation']) else '',
                'driver_full_name': str(row['FullName']) if pd.notna(row['FullName']) else '',
                'team_name': str(row['TeamName']) if pd.notna(row['TeamName']) else '',
                'points': float(row['Points']) if pd.notna(row['Points']) else None,
                'status': str(row['Status']) if pd.notna(row['Status']) else None,
                'grid_position': int(row['GridPosition']) if pd.notna(row['GridPosition']) else None,
            }
            race_results.append(result)
        
        return race_results
    
    except Exception as e:
        print(f"Error fetching race results: {e}")
        return []

