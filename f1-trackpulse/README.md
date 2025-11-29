# F1 TrackPulse

A full-stack web application that visualizes Formula 1 track data, including historical temperature analysis and session history, using telemetry and weather data from the FastF1 library.

![Project Status](https://img.shields.io/badge/status-complete-success)
![Backend](https://img.shields.io/badge/backend-FastAPI-009688)
![Frontend](https://img.shields.io/badge/frontend-React-61DAFB)
![Database](https://img.shields.io/badge/database-PostgreSQL-336791)

## ✨ Features

- 🗺️ **Interactive Map**: Leaflet-powered map displaying all F1 circuits worldwide
- 🏁 **Circuit Selection**: Click any circuit to view detailed event history
- 📅 **Year & Event Filtering**: Browse F1 events by year and circuit
- 🏎️ **Session Analysis**: View Practice, Qualifying, Sprint, and Race sessions
- 🌡️ **Temperature Visualization**: Real-time air and track temperature charts
- 📊 **Weather Analytics**: Comprehensive weather data analysis with Recharts
- 🎨 **Modern UI**: Built with Shadcn UI and Tailwind CSS
- ⚡ **Fast Performance**: Zustand state management and optimized rendering
- 🐳 **Docker Ready**: Complete containerization for easy deployment

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - Async ORM for PostgreSQL
- **FastF1** - F1 telemetry and weather data
- **PostgreSQL** - Relational database
- **Alembic** - Database migrations

### Frontend
- **React 18** - UI library
- **TypeScript** - Type safety
- **Vite** - Build tool and dev server
- **Zustand** - State management
- **Shadcn UI** - Component library
- **Tailwind CSS v4** - Styling
- **Leaflet** - Interactive maps
- **Recharts** - Data visualization
- **Axios** - HTTP client
- **lucide-react** - Icon library

### DevOps
- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration
- **Nginx** - Frontend web server

## 🚀 Quick Start

### Using Docker (Recommended)

1. **Start all services:**
   ```bash
   docker-compose up --build
   ```

2. **Populate the database:**
   ```bash
   docker-compose exec backend python scripts/populate_db.py
   ```

3. **Access the application:**
   - Frontend: http://localhost
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

See [DOCKER.md](DOCKER.md) for detailed Docker instructions.

### Manual Setup

#### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # Linux/Mac
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create PostgreSQL database:
   ```sql
   CREATE DATABASE f1_trackpulse;
   ```

5. Update database credentials in `database.py` if needed

6. Populate the database:
   ```bash
   python scripts/populate_db.py
   ```

7. Run the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```

See [backend/SETUP.md](backend/SETUP.md) for detailed backend setup.

#### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```

4. Open http://localhost:5173 in your browser

## 📁 Project Structure

```
f1-trackpulse/
├── backend/                    # FastAPI application
│   ├── api/                    # API endpoints
│   │   ├── circuits.py         # Circuit endpoints
│   │   ├── events.py           # Event endpoints
│   │   └── sessions.py         # Session endpoints
│   ├── scripts/                # Utility scripts
│   │   └── populate_db.py      # Database population
│   ├── database.py             # Database configuration
│   ├── models.py               # SQLAlchemy models
│   ├── schemas.py              # Pydantic schemas
│   ├── fastf1_client.py        # FastF1 integration
│   ├── main.py                 # FastAPI app entry
│   ├── requirements.txt        # Python dependencies
│   └── Dockerfile              # Backend Docker config
├── frontend/                   # Vite React application
│   ├── src/
│   │   ├── components/         # React components
│   │   │   ├── ui/             # Shadcn UI components
│   │   │   ├── Map.tsx         # Interactive map
│   │   │   ├── Sidebar.tsx     # Control panel
│   │   │   └── TemperatureChart.tsx  # Weather charts
│   │   ├── services/           # API service layer
│   │   │   └── api.ts          # Axios API calls
│   │   ├── store/              # State management
│   │   │   └── appStore.ts     # Zustand store
│   │   ├── types/              # TypeScript types
│   │   │   └── index.ts        # Type definitions
│   │   ├── App.tsx             # Main app component
│   │   └── main.tsx            # Entry point
│   ├── Dockerfile              # Frontend Docker config
│   ├── nginx.conf              # Nginx configuration
│   └── package.json            # Node dependencies
├── docker-compose.yml          # Docker Compose config
├── DOCKER.md                   # Docker documentation
└── README.md                   # This file
```

## 🎯 Usage

1. **Select a Circuit**: Click on any circuit marker on the map
2. **Choose a Year**: Select a year from the dropdown in the sidebar
3. **Pick an Event**: Choose a specific Grand Prix event
4. **Select a Session**: Pick a session (Practice, Qualifying, Sprint, Race)
5. **View Analysis**: Temperature chart appears at the bottom with weather data

## 📊 API Endpoints

### Circuits
- `GET /circuits/` - List all circuits
- `GET /circuits/{circuit_id}` - Get circuit details

### Events
- `GET /events/` - List events (filterable by year, circuit)
- `GET /events/{event_id}` - Get event details
- `GET /events/{event_id}/sessions` - Get event sessions

### Sessions
- `GET /sessions/{session_id}` - Get session details
- `GET /sessions/{session_id}/weather` - Get weather data

Interactive API documentation available at: http://localhost:8000/docs

## 🛠️ Development

### Backend Development
```bash
cd backend
.\venv\Scripts\activate
uvicorn main:app --reload
```

### Frontend Development
```bash
cd frontend
npm run dev
```

### Database Migrations
```bash
cd backend
alembic revision --autogenerate -m "description"
alembic upgrade head
```

## 🐳 Docker Commands

```bash
# Start services
docker-compose up

# Build and start
docker-compose up --build

# Stop services
docker-compose down

# View logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Populate database
docker-compose exec backend python scripts/populate_db.py
```

## 📝 License

This project is for educational purposes.

## 🙏 Acknowledgments

- **FastF1** - For providing F1 telemetry and weather data
- **Shadcn UI** - For beautiful UI components
- **OpenStreetMap** - For map tiles
- **Formula 1** - For the amazing sport

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

**Built with ❤️ for F1 enthusiasts**
