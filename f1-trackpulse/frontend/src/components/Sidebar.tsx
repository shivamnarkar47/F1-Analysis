import React, { useEffect, useState } from 'react';
import { useAppStore } from '../store/appStore';
import { eventAPI } from '../services/api';
import type { Event, Session } from '../types';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from './ui/select';
import { Badge } from './ui/badge';
import { ScrollArea } from './ui/scroll-area';
import { Separator } from './ui/separator';
import { Calendar, Clock, Flag, Loader2 } from 'lucide-react';

const Sidebar: React.FC = () => {
    const { selectedCircuit, selectedYear, selectedEvent, selectedSession, setSelectedYear, setSelectedEvent, setSelectedSession } = useAppStore();

    const [events, setEvents] = useState<Event[]>([]);
    const [sessions, setSessions] = useState<Session[]>([]);
    const [loadingEvents, setLoadingEvents] = useState(false);
    const [loadingSessions, setLoadingSessions] = useState(false);
    const [availableYears, setAvailableYears] = useState<number[]>([]);

    // Fetch events when circuit is selected
    useEffect(() => {
        if (!selectedCircuit) {
            setEvents([]);
            setAvailableYears([]);
            setSelectedYear(null);
            setSelectedEvent(null);
            setSessions([]);
            return;
        }

        const fetchEvents = async () => {
            try {
                setLoadingEvents(true);
                const data = await eventAPI.getAll({ circuit_id: selectedCircuit.id });
                setEvents(data);

                // Extract unique years
                const years = [...new Set(data.map(e => e.year))].sort((a, b) => b - a);
                setAvailableYears(years);

                // Auto-select most recent year
                if (years.length > 0 && !selectedYear) {
                    setSelectedYear(years[0]);
                }
            } catch (error) {
                console.error('Error fetching events:', error);
            } finally {
                setLoadingEvents(false);
            }
        };

        fetchEvents();
    }, [selectedCircuit]);

    // Fetch sessions when event is selected
    useEffect(() => {
        if (!selectedEvent) {
            setSessions([]);
            setSelectedSession(null);
            return;
        }

        const fetchSessions = async () => {
            try {
                setLoadingSessions(true);
                const data = await eventAPI.getSessions(selectedEvent.id);
                setSessions(data);
            } catch (error) {
                console.error('Error fetching sessions:', error);
            } finally {
                setLoadingSessions(false);
            }
        };

        fetchSessions();
    }, [selectedEvent]);

    // Filter events by selected year
    const filteredEvents = selectedYear
        ? events.filter(e => e.year === selectedYear)
        : events;

    // Handle year change
    const handleYearChange = (year: string) => {
        const yearNum = parseInt(year);
        setSelectedYear(yearNum);
        setSelectedEvent(null);
        setSelectedSession(null);
    };

    // Handle event change
    const handleEventChange = (eventId: string) => {
        const event = events.find(e => e.id === parseInt(eventId));
        setSelectedEvent(event || null);
        setSelectedSession(null);
    };

    // Handle session change
    const handleSessionChange = (sessionId: string) => {
        const session = sessions.find(s => s.id === parseInt(sessionId));
        setSelectedSession(session || null);
    };

    // Get session badge variant
    const getSessionBadgeVariant = (sessionName: string) => {
        if (sessionName === 'R') return 'default';
        if (sessionName === 'Q') return 'secondary';
        if (sessionName === 'S') return 'outline';
        return 'outline';
    };

    if (!selectedCircuit) {
        return (
            <Card className="w-80 shadow-xl">
                <CardHeader>
                    <CardTitle className="text-lg">Track Analysis</CardTitle>
                    <CardDescription>Select a circuit on the map to begin</CardDescription>
                </CardHeader>
                <CardContent className="flex items-center justify-center py-8">
                    <div className="text-center text-muted-foreground">
                        <Flag className="h-12 w-12 mx-auto mb-2 opacity-50" />
                        <p className="text-sm">Click on any circuit marker</p>
                    </div>
                </CardContent>
            </Card>
        );
    }

    return (
        <Card className="w-80 shadow-xl">
            <CardHeader className="pb-3">
                <CardTitle className="text-lg">Track Analysis</CardTitle>
                <CardDescription>{selectedCircuit.circuit_name}</CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
                {/* Year Selection */}
                <div className="space-y-2">
                    <label className="text-sm font-medium flex items-center gap-2">
                        <Calendar className="h-4 w-4" />
                        Year
                    </label>
                    {loadingEvents ? (
                        <div className="flex items-center justify-center py-2">
                            <Loader2 className="h-4 w-4 animate-spin" />
                        </div>
                    ) : (
                        <Select value={selectedYear?.toString()} onValueChange={handleYearChange}>
                            <SelectTrigger>
                                <SelectValue placeholder="Select year" />
                            </SelectTrigger>
                            <SelectContent>
                                {availableYears.map(year => (
                                    <SelectItem key={year} value={year.toString()}>
                                        {year}
                                    </SelectItem>
                                ))}
                            </SelectContent>
                        </Select>
                    )}
                </div>

                <Separator />

                {/* Event Selection */}
                {selectedYear && (
                    <div className="space-y-2">
                        <label className="text-sm font-medium flex items-center gap-2">
                            <Flag className="h-4 w-4" />
                            Event
                        </label>
                        <Select
                            value={selectedEvent?.id.toString()}
                            onValueChange={handleEventChange}
                            disabled={filteredEvents.length === 0}
                        >
                            <SelectTrigger>
                                <SelectValue placeholder="Select event" />
                            </SelectTrigger>
                            <SelectContent>
                                {filteredEvents.map(event => (
                                    <SelectItem key={event.id} value={event.id.toString()}>
                                        Round {event.round}: {event.event_name}
                                    </SelectItem>
                                ))}
                            </SelectContent>
                        </Select>
                    </div>
                )}

                <Separator />

                {/* Session Selection */}
                {selectedEvent && (
                    <div className="space-y-2">
                        <label className="text-sm font-medium flex items-center gap-2">
                            <Clock className="h-4 w-4" />
                            Session
                        </label>
                        {loadingSessions ? (
                            <div className="flex items-center justify-center py-2">
                                <Loader2 className="h-4 w-4 animate-spin" />
                            </div>
                        ) : (
                            <ScrollArea className="h-32">
                                <div className="space-y-2">
                                    {sessions.map(session => (
                                        <button
                                            key={session.id}
                                            onClick={() => handleSessionChange(session.id.toString())}
                                            className={`w-full text-left px-3 py-2 rounded-md transition-colors ${selectedSession?.id === session.id
                                                ? 'bg-primary text-primary-foreground'
                                                : 'hover:bg-accent'
                                                }`}
                                        >
                                            <div className="flex items-center justify-between">
                                                <span className="text-sm font-medium">
                                                    {session.session_name === 'R' && 'Race'}
                                                    {session.session_name === 'Q' && 'Qualifying'}
                                                    {session.session_name === 'S' && 'Sprint'}
                                                    {session.session_name === 'FP1' && 'Practice 1'}
                                                    {session.session_name === 'FP2' && 'Practice 2'}
                                                    {session.session_name === 'FP3' && 'Practice 3'}
                                                </span>
                                                <Badge variant={getSessionBadgeVariant(session.session_name)}>
                                                    {session.session_name}
                                                </Badge>
                                            </div>
                                        </button>
                                    ))}
                                </div>
                            </ScrollArea>
                        )}
                    </div>
                )}

                {/* Selected Session Info */}
                {selectedSession && (
                    <>
                        <Separator />
                        <div className="rounded-lg bg-muted p-3 space-y-1">
                            <p className="text-xs font-medium text-muted-foreground">Selected</p>
                            <p className="text-sm font-semibold">
                                {selectedEvent?.event_name} - {selectedSession.session_name}
                            </p>
                            <p className="text-xs text-muted-foreground">
                                {selectedYear}
                            </p>
                        </div>
                    </>
                )}
            </CardContent>
        </Card>
    );
};

export default Sidebar;
