import React, { useEffect, useState } from 'react';
import { sessionAPI } from '../services/api';
import type { WeatherSample } from '../types';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { Loader2, CloudRain } from 'lucide-react';

interface TemperatureChartProps {
    sessionId: number;
    sessionName: string;
}

const TemperatureChart: React.FC<TemperatureChartProps> = ({ sessionId, sessionName }) => {
    const [weatherData, setWeatherData] = useState<WeatherSample[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const fetchWeatherData = async () => {
            try {
                setLoading(true);
                setError(null);
                const data = await sessionAPI.getWeather(sessionId);
                setWeatherData(data);
            } catch (err) {
                setError('Failed to load weather data');
                console.error('Error fetching weather data:', err);
            } finally {
                setLoading(false);
            }
        };

        fetchWeatherData();
    }, [sessionId]);

    // Format data for Recharts
    const chartData = weatherData.map((sample) => ({
        time: new Date(sample.sample_date).toLocaleTimeString('en-US', {
            hour: '2-digit',
            minute: '2-digit'
        }),
        airTemp: sample.air_temp,
        trackTemp: sample.track_temp,
        humidity: sample.humidity,
    }));

    if (loading) {
        return (
            <Card className="w-full">
                <CardHeader>
                    <CardTitle>Temperature Analysis</CardTitle>
                    <CardDescription>{sessionName}</CardDescription>
                </CardHeader>
                <CardContent className="flex items-center justify-center py-12">
                    <div className="text-center">
                        <Loader2 className="h-8 w-8 animate-spin mx-auto mb-2" />
                        <p className="text-sm text-muted-foreground">Loading weather data...</p>
                    </div>
                </CardContent>
            </Card>
        );
    }

    if (error || weatherData.length === 0) {
        return (
            <Card className="w-full">
                <CardHeader>
                    <CardTitle>Temperature Analysis</CardTitle>
                    <CardDescription>{sessionName}</CardDescription>
                </CardHeader>
                <CardContent className="flex items-center justify-center py-12">
                    <div className="text-center text-muted-foreground">
                        <CloudRain className="h-12 w-12 mx-auto mb-2 opacity-50" />
                        <p className="text-sm">
                            {error || 'No weather data available for this session'}
                        </p>
                    </div>
                </CardContent>
            </Card>
        );
    }

    return (
        <Card className="w-full">
            <CardHeader>
                <CardTitle>Temperature Analysis</CardTitle>
                <CardDescription>
                    {sessionName} - {weatherData.length} data points
                </CardDescription>
            </CardHeader>
            <CardContent>
                <ResponsiveContainer width="100%" height={400}>
                    <LineChart data={chartData}>
                        <CartesianGrid strokeDasharray="3 3" className="stroke-muted" />
                        <XAxis
                            dataKey="time"
                            tick={{ fontSize: 12 }}
                            interval="preserveStartEnd"
                        />
                        <YAxis
                            label={{ value: 'Temperature (°C)', angle: -90, position: 'insideLeft' }}
                            tick={{ fontSize: 12 }}
                        />
                        <Tooltip
                            contentStyle={{
                                backgroundColor: 'hsl(var(--card))',
                                border: '1px solid hsl(var(--border))',
                                borderRadius: '8px'
                            }}
                        />
                        <Legend />
                        <Line
                            type="monotone"
                            dataKey="airTemp"
                            stroke="hsl(var(--chart-1))"
                            name="Air Temperature"
                            strokeWidth={2}
                            dot={false}
                        />
                        <Line
                            type="monotone"
                            dataKey="trackTemp"
                            stroke="hsl(var(--chart-2))"
                            name="Track Temperature"
                            strokeWidth={2}
                            dot={false}
                        />
                    </LineChart>
                </ResponsiveContainer>

                {/* Summary Stats */}
                <div className="grid grid-cols-2 gap-4 mt-6">
                    <div className="rounded-lg border p-3">
                        <p className="text-xs font-medium text-muted-foreground mb-1">Avg Air Temp</p>
                        <p className="text-2xl font-bold">
                            {(weatherData.reduce((sum, d) => sum + (d.air_temp || 0), 0) / weatherData.length).toFixed(1)}°C
                        </p>
                    </div>
                    <div className="rounded-lg border p-3">
                        <p className="text-xs font-medium text-muted-foreground mb-1">Avg Track Temp</p>
                        <p className="text-2xl font-bold">
                            {(weatherData.reduce((sum, d) => sum + (d.track_temp || 0), 0) / weatherData.length).toFixed(1)}°C
                        </p>
                    </div>
                </div>
            </CardContent>
        </Card>
    );
};

export default TemperatureChart;
