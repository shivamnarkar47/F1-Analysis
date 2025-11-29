// TypeScript types for F1 TrackPulse

export interface Circuit {
  id: number;
  circuit_name: string;
  location: string;
  country: string;
  lat: number;
  lng: number;
}

export interface Event {
  id: number;
  year: number;
  round: number;
  event_name: string;
  official_event_name: string;
  circuit_id: number;
  circuit?: Circuit;
}

export interface Session {
  id: number;
  event_id: number;
  session_name: string;
  session_date: string | null;
}

export interface WeatherSample {
  id: number;
  session_id: number;
  sample_date: string;
  air_temp: number | null;
  track_temp: number | null;
  humidity: number | null;
}

export interface RaceResult {
  id: number;
  session_id: number;
  position: number;
  driver_number: number | null;
  driver_abbreviation: string;
  driver_full_name: string;
  team_name: string;
  points: number | null;
  status: string | null;
  grid_position: number | null;
}

