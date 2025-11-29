import axios from 'axios';
import type { Circuit, Event, Session, WeatherSample, RaceResult } from '../types';

// Base URL for the API - update this if your backend runs on a different port
const API_BASE_URL = 'http://localhost:8001';

// Create axios instance with default config
const api = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

// Circuit API calls
export const circuitAPI = {
    getAll: async (): Promise<Circuit[]> => {
        const response = await api.get<Circuit[]>('/circuits/');
        return response.data;
    },

    getById: async (id: number): Promise<Circuit> => {
        const response = await api.get<Circuit>(`/circuits/${id}`);
        return response.data;
    },
};

// Event API calls
export const eventAPI = {
    getAll: async (params?: { year?: number; circuit_id?: number }): Promise<Event[]> => {
        const response = await api.get<Event[]>('/events/', { params });
        return response.data;
    },

    getById: async (id: number): Promise<Event> => {
        const response = await api.get<Event>(`/events/${id}`);
        return response.data;
    },

    getSessions: async (eventId: number): Promise<Session[]> => {
        const response = await api.get<Session[]>(`/events/${eventId}/sessions`);
        return response.data;
    },
};

// Session API calls
export const sessionAPI = {
    getById: async (id: number): Promise<Session> => {
        const response = await api.get<Session>(`/sessions/${id}`);
        return response.data;
    },

    getWeather: async (sessionId: number): Promise<WeatherSample[]> => {
        const response = await api.get<WeatherSample[]>(`/sessions/${sessionId}/weather`);
        return response.data;
    },

    getRaceResults: async (sessionId: number): Promise<RaceResult[]> => {
        const response = await api.get<RaceResult[]>(`/sessions/${sessionId}/results`);
        return response.data;
    },
};

export default api;

