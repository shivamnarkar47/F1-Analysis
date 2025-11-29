import { create } from 'zustand';
import type { Circuit, Event, Session } from '../types';

interface AppState {
    selectedCircuit: Circuit | null;
    selectedYear: number | null;
    selectedEvent: Event | null;
    selectedSession: Session | null;
    setSelectedCircuit: (circuit: Circuit | null) => void;
    setSelectedYear: (year: number | null) => void;
    setSelectedEvent: (event: Event | null) => void;
    setSelectedSession: (session: Session | null) => void;
    resetSelection: () => void;
}

export const useAppStore = create<AppState>((set) => ({
    selectedCircuit: null,
    selectedYear: null,
    selectedEvent: null,
    selectedSession: null,
    setSelectedCircuit: (circuit) => set({ selectedCircuit: circuit }),
    setSelectedYear: (year) => set({ selectedYear: year }),
    setSelectedEvent: (event) => set({ selectedEvent: event }),
    setSelectedSession: (session) => set({ selectedSession: session }),
    resetSelection: () => set({
        selectedCircuit: null,
        selectedYear: null,
        selectedEvent: null,
        selectedSession: null,
    }),
}));
