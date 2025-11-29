import Map from './components/Map';
import Sidebar from './components/Sidebar';
import RaceResults from './components/RaceResults';
import { useAppStore } from './store/appStore';
import './App.css';

function App() {
    const { selectedSession } = useAppStore();

    return (
        <div className="app relative">
            <Map />

            {/* Sidebar - Right side */}
            <div className="absolute top-4 right-4 ">
                <Sidebar />
            </div>

            {/* Race Results - Bottom (shows for all sessions) */}
            {selectedSession && (
                <div className="absolute bottom-4 left-4 right-4  max-w-4xl mx-auto">
                    <RaceResults
                        sessionId={selectedSession.id}
                        sessionName={selectedSession.session_name}
                    />
                </div>
            )}
        </div>
    );
}

export default App;

