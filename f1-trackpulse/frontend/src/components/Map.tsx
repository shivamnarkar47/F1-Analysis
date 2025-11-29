import React, { useEffect, useState } from 'react';
import { MapContainer, TileLayer, Marker, Popup, useMap } from 'react-leaflet';
import { type LatLngExpression } from 'leaflet';
import 'leaflet/dist/leaflet.css';
import { circuitAPI } from '../services/api';
import { useAppStore } from '../store/appStore';
import type { Circuit } from '../types';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { Loader2, MapPin, X } from 'lucide-react';

// Fix for default marker icons in React-Leaflet
import L from 'leaflet';
import markerIcon2x from 'leaflet/dist/images/marker-icon-2x.png';
import markerIcon from 'leaflet/dist/images/marker-icon.png';
import markerShadow from 'leaflet/dist/images/marker-shadow.png';

delete (L.Icon.Default.prototype as any)._getIconUrl;
L.Icon.Default.mergeOptions({
    iconUrl: markerIcon,
    iconRetinaUrl: markerIcon2x,
    shadowUrl: markerShadow,
});

// Component to handle map view changes
const MapViewController: React.FC<{ center: LatLngExpression; zoom: number }> = ({ center, zoom }) => {
    const map = useMap();

    useEffect(() => {
        map.setView(center, zoom);
    }, [center, zoom, map]);

    return null;
};

const Map: React.FC = () => {
    const [circuits, setCircuits] = useState<Circuit[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);
    const [mapCenter, setMapCenter] = useState<LatLngExpression>([47.0, 8.0]); // Center of Europe
    const [mapZoom, setMapZoom] = useState(4);

    const { selectedCircuit, setSelectedCircuit } = useAppStore();

    useEffect(() => {
        const fetchCircuits = async () => {
            try {
                setLoading(true);
                const data = await circuitAPI.getAll();
                setCircuits(data);
                setError(null);
            } catch (err) {
                setError('Failed to load circuits. Make sure the backend is running.');
                console.error('Error fetching circuits:', err);
            } finally {
                setLoading(false);
            }
        };

        fetchCircuits();
    }, []);

    const handleMarkerClick = (circuit: Circuit) => {
        setSelectedCircuit(circuit);
        setMapCenter([circuit.lat, circuit.lng]);
        setMapZoom(10);
    };

    const handleClearSelection = () => {
        setSelectedCircuit(null);
        setMapCenter([47.0, 8.0]);
        setMapZoom(4);
    };

    if (loading) {
        return (
            <div className="h-screen w-full flex items-center justify-center bg-gradient-to-br from-violet-600 via-purple-600 to-indigo-700">
                <div className="text-center text-white">
                    <Loader2 className="h-12 w-12 animate-spin mx-auto mb-4" />
                    <p className="text-lg font-medium">Loading F1 Circuits...</p>
                </div>
            </div>
        );
    }

    if (error) {
        return (
            <div className="h-screen w-full flex items-center justify-center bg-gradient-to-br from-violet-600 via-purple-600 to-indigo-700">
                <Card className="max-w-md">
                    <CardHeader>
                        <CardTitle className="text-destructive">⚠️ Error</CardTitle>
                        <CardDescription>{error}</CardDescription>
                    </CardHeader>
                    <CardContent>
                        <Button onClick={() => window.location.reload()} className="w-full">
                            Retry
                        </Button>
                    </CardContent>
                </Card>
            </div>
        );
    }

    return (
        <div className="h-screen w-full relative">
            {selectedCircuit && (
                <Card className="absolute top-4 left-4 z-[1000] w-80 shadow-xl animate-in slide-in-from-top-4 duration-300">
                    <CardHeader className="pb-3">
                        <div className="flex items-start justify-between">
                            <div className="flex-1">
                                <CardTitle className="text-lg">{selectedCircuit.circuit_name}</CardTitle>
                                <CardDescription className="mt-1 space-y-1">
                                    <div className="flex items-center gap-1.5">
                                        <MapPin className="h-3.5 w-3.5" />
                                        <span>{selectedCircuit.location}</span>
                                    </div>
                                    <div className="flex items-center gap-1.5">
                                        <span className="text-base">🌍</span>
                                        <span>{selectedCircuit.country}</span>
                                    </div>
                                </CardDescription>
                            </div>
                            <Button
                                variant="ghost"
                                size="icon"
                                className="h-8 w-8 -mt-1 -mr-2"
                                onClick={handleClearSelection}
                            >
                                <X className="h-4 w-4" />
                            </Button>
                        </div>
                    </CardHeader>
                </Card>
            )}

            <MapContainer
                center={mapCenter}
                zoom={mapZoom}
                style={{ height: '100%', width: '100%' }}
                scrollWheelZoom={true}
                className="z-0"
            >
                <MapViewController center={mapCenter} zoom={mapZoom} />
                <TileLayer
                    attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
                    url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                />
                {circuits.map((circuit) => (
                    <Marker
                        key={circuit.id}
                        position={[circuit.lat, circuit.lng]}
                        eventHandlers={{
                            click: () => handleMarkerClick(circuit),
                        }}
                    >
                        <Popup>
                            <div className="min-w-[150px]">
                                <h4 className="font-semibold text-sm mb-1">
                                    {circuit.circuit_name}
                                </h4>
                                <p className="text-xs text-muted-foreground">
                                    {circuit.location}, {circuit.country}
                                </p>
                            </div>
                        </Popup>
                    </Marker>
                ))}
            </MapContainer>
        </div>
    );
};

export default Map;
