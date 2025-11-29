# F1 TrackPulse - Docker Deployment

## Prerequisites

- Docker Desktop installed
- Docker Compose installed

## Quick Start

1. **Build and start all services:**
   ```bash
   docker-compose up --build
   ```

2. **Access the application:**
   - Frontend: http://localhost
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

3. **Populate the database:**
   ```bash
   docker-compose exec backend python scripts/populate_db.py
   ```

## Services

### Database (PostgreSQL)
- Port: 5432
- Database: f1_trackpulse
- User: postgres
- Password: postgres

### Backend (FastAPI)
- Port: 8000
- Auto-reload enabled in development
- FastF1 cache stored in Docker volume

### Frontend (React + Nginx)
- Port: 80
- Production build served by Nginx
- Gzip compression enabled

## Development

### Backend Development
```bash
# View backend logs
docker-compose logs -f backend

# Run database migrations
docker-compose exec backend alembic upgrade head

# Access backend shell
docker-compose exec backend bash
```

### Frontend Development
For development, it's recommended to run the frontend locally:
```bash
cd frontend
npm run dev
```

## Production Deployment

1. **Update environment variables:**
   - Create `.env` file in backend directory
   - Update `DATABASE_URL` with production credentials

2. **Build for production:**
   ```bash
   docker-compose -f docker-compose.prod.yml up --build -d
   ```

3. **Scale services:**
   ```bash
   docker-compose up --scale backend=3
   ```

## Stopping Services

```bash
# Stop all services
docker-compose down

# Stop and remove volumes
docker-compose down -v
```

## Troubleshooting

### Database Connection Issues
```bash
# Check database health
docker-compose ps

# Restart database
docker-compose restart db
```

### Backend Issues
```bash
# View backend logs
docker-compose logs backend

# Rebuild backend
docker-compose up --build backend
```

### Clear Cache
```bash
# Remove FastF1 cache
docker volume rm f1-trackpulse_fastf1_cache
```
