from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


# Circuit Schemas
class CircuitBase(BaseModel):
    circuit_name: str
    location: str
    country: str
    lat: float
    lng: float


class CircuitCreate(CircuitBase):
    pass


class Circuit(CircuitBase):
    id: int

    class Config:
        from_attributes = True


# Event Schemas
class EventBase(BaseModel):
    year: int
    round: int
    event_name: str
    official_event_name: str


class EventCreate(EventBase):
    circuit_id: int


class Event(EventBase):
    id: int
    circuit_id: int

    class Config:
        from_attributes = True


class EventWithCircuit(Event):
    circuit: Circuit


# Session Schemas
class SessionBase(BaseModel):
    session_name: str
    session_date: Optional[datetime] = None


class SessionCreate(SessionBase):
    event_id: int


class Session(SessionBase):
    id: int
    event_id: int

    class Config:
        from_attributes = True


# WeatherSample Schemas
class WeatherSampleBase(BaseModel):
    sample_date: datetime
    air_temp: Optional[float] = None
    track_temp: Optional[float] = None
    humidity: Optional[int] = None


class WeatherSampleCreate(WeatherSampleBase):
    session_id: int


class WeatherSample(WeatherSampleBase):
    id: int
    session_id: int

    class Config:
        from_attributes = True


# RaceResult Schemas
class RaceResultBase(BaseModel):
    position: int
    driver_number: Optional[int] = None
    driver_abbreviation: str
    driver_full_name: str
    team_name: str
    points: Optional[float] = None
    status: Optional[str] = None
    grid_position: Optional[int] = None


class RaceResultCreate(RaceResultBase):
    session_id: int


class RaceResult(RaceResultBase):
    id: int
    session_id: int

    class Config:
        from_attributes = True

