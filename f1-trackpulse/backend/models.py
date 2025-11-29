from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Circuit(Base):
    __tablename__ = "circuits"

    id = Column(Integer, primary_key=True, index=True)
    circuit_name = Column(String, unique=True, nullable=False, index=True)
    location = Column(String, nullable=False)
    country = Column(String, nullable=False)
    lat = Column(Float, nullable=False)
    lng = Column(Float, nullable=False)

    # Relationships
    events = relationship("Event", back_populates="circuit")


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    year = Column(Integer, nullable=False, index=True)
    round = Column(Integer, nullable=False)
    event_name = Column(String, nullable=False)
    circuit_id = Column(Integer, ForeignKey("circuits.id"), nullable=False)
    official_event_name = Column(String, nullable=False)

    # Relationships
    circuit = relationship("Circuit", back_populates="events")
    sessions = relationship("Session", back_populates="event")


class Session(Base):
    __tablename__ = "sessions"

    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)
    session_name = Column(String, nullable=False)  # 'FP1', 'FP2', 'FP3', 'Q', 'S', 'R'
    session_date = Column(DateTime, nullable=True)

    # Relationships
    event = relationship("Event", back_populates="sessions")
    weather_samples = relationship("WeatherSample", back_populates="session")
    race_results = relationship("RaceResult", back_populates="session")


class WeatherSample(Base):
    __tablename__ = "weather_samples"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("sessions.id"), nullable=False)
    sample_date = Column(DateTime, nullable=False)
    air_temp = Column(Float, nullable=True)
    track_temp = Column(Float, nullable=True)
    humidity = Column(Integer, nullable=True)

    # Relationships
    session = relationship("Session", back_populates="weather_samples")


class RaceResult(Base):
    __tablename__ = "race_results"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("sessions.id"), nullable=False)
    position = Column(Integer, nullable=False)  # Finishing position
    driver_number = Column(Integer, nullable=True)  # Driver's race number
    driver_abbreviation = Column(String, nullable=False)  # e.g., "VER", "HAM"
    driver_full_name = Column(String, nullable=False)  # Full driver name
    team_name = Column(String, nullable=False)  # Team name
    points = Column(Float, nullable=True)  # Championship points earned
    status = Column(String, nullable=True)  # e.g., "Finished", "DNF", "+1 Lap"
    grid_position = Column(Integer, nullable=True)  # Starting grid position

    # Relationships
    session = relationship("Session", back_populates="race_results")
