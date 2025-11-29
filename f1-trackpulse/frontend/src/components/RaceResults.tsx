import React, { useEffect, useState } from 'react';
import { sessionAPI } from '../services/api';
import type { RaceResult } from '../types';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from './ui/table';
import { Loader2, Trophy } from 'lucide-react';
import { ScrollArea } from './ui/scroll-area';

interface RaceResultsProps {
    sessionId: number;
    sessionName: string;
}

const RaceResults: React.FC<RaceResultsProps> = ({ sessionId, sessionName }) => {
    const [results, setResults] = useState<RaceResult[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const fetchRaceResults = async () => {
            try {
                setLoading(true);
                setError(null);
                const data = await sessionAPI.getRaceResults(sessionId);
                setResults(data);
            } catch (err) {
                setError('Failed to load race results');
                console.error('Error fetching race results:', err);
            } finally {
                setLoading(false);
            }
        };

        fetchRaceResults();
    }, [sessionId]);

    if (loading) {
        return (
            <Card className="w-full">
                <CardHeader>
                    <CardTitle>Race Results</CardTitle>
                    <CardDescription>{sessionName}</CardDescription>
                </CardHeader>
                <CardContent className="flex items-center justify-center py-12">
                    <div className="text-center">
                        <Loader2 className="h-8 w-8 animate-spin mx-auto mb-2" />
                        <p className="text-sm text-muted-foreground">Loading race results...</p>
                    </div>
                </CardContent>
            </Card>
        );
    }

    if (error || results.length === 0) {
        return (
            <Card className="w-full">
                <CardHeader>
                    <CardTitle>Race Results</CardTitle>
                    <CardDescription>{sessionName}</CardDescription>
                </CardHeader>
                <CardContent className="flex items-center justify-center py-12">
                    <div className="text-center text-muted-foreground">
                        <Trophy className="h-12 w-12 mx-auto mb-2 opacity-50" />
                        <p className="text-sm">
                            {error || 'No race results available for this session'}
                        </p>
                    </div>
                </CardContent>
            </Card>
        );
    }

    return (
        <Card className="w-full">
            <CardHeader>
                <CardTitle>Race Results</CardTitle>
                <CardDescription>
                    {sessionName} - {results.length} drivers
                </CardDescription>
            </CardHeader>
            <CardContent>
                <ScrollArea className="rounded-md border h-[calc(100vh-30rem)]">
                    <Table>
                        <TableHeader>
                            <TableRow>
                                <TableHead className="w-16">Pos</TableHead>
                                <TableHead className="w-16">No.</TableHead>
                                <TableHead>Driver</TableHead>
                                <TableHead>Team</TableHead>
                                <TableHead className="w-16 text-center">Grid</TableHead>
                                <TableHead className="w-20 text-center">Points</TableHead>
                                <TableHead>Status</TableHead>
                            </TableRow>
                        </TableHeader>
                        <TableBody>
                            {results.map((result) => (
                                <TableRow key={result.id}>
                                    <TableCell className="font-bold">
                                        {result.position || '-'}
                                    </TableCell>
                                    <TableCell className="text-muted-foreground">
                                        {result.driver_number || '-'}
                                    </TableCell>
                                    <TableCell>
                                        <div>
                                            <div className="font-medium">{result.driver_abbreviation}</div>
                                            <div className="text-xs text-muted-foreground">
                                                {result.driver_full_name}
                                            </div>
                                        </div>
                                    </TableCell>
                                    <TableCell className="text-sm">{result.team_name}</TableCell>
                                    <TableCell className="text-center text-muted-foreground">
                                        {result.grid_position || '-'}
                                    </TableCell>
                                    <TableCell className="text-center font-medium">
                                        {result.points !== null && result.points > 0 ? result.points : '-'}
                                    </TableCell>
                                    <TableCell className="text-sm text-muted-foreground">
                                        {result.status || '-'}
                                    </TableCell>
                                </TableRow>
                            ))}
                        </TableBody>
                    </Table>
                </ScrollArea>
            </CardContent>
        </Card>
    );
};

export default RaceResults;
