# Backend Setup Instructions

## Prerequisites

1. **Python 3.13** (already installed)
2. **PostgreSQL** - Install and create a database named `f1_trackpulse`

## Setup Steps

### 1. Virtual Environment (Already Created)

The virtual environment has been created and all dependencies are installed.

To activate it in the future:
```powershell
.\venv\Scripts\Activate.ps1
```

### 2. Database Configuration

Update the database connection string in `database.py` if needed:
```python
DATABASE_URL = "postgresql+asyncpg://postgres:postgres@localhost:5432/f1_trackpulse"
```

Replace `postgres:postgres` with your PostgreSQL username and password.

### 3. Create PostgreSQL Database

Open PostgreSQL and create the database:
```sql
CREATE DATABASE f1_trackpulse;
```

Or use command line:
```powershell
createdb f1_trackpulse
```

### 4. Populate the Database

Run the population script to fetch F1 data and populate the database:
```powershell
.\venv\Scripts\python scripts\populate_db.py
```

This will:
- Create all database tables
- Fetch F1 circuits and events from 2020-2024
- Populate the database with session information

**Note**: This may take several minutes as it downloads data from FastF1.

### 5. Start the API Server

```powershell
.\venv\Scripts\uvicorn main:app --reload
```

The API will be available at: `http://localhost:8000`

### 6. Test the API

- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Get Circuits**: http://localhost:8000/circuits/
- **Get Events**: http://localhost:8000/events/?year=2024

## Troubleshooting

### PostgreSQL Connection Issues

If you get connection errors:
1. Ensure PostgreSQL is running
2. Check the database exists: `psql -l`
3. Verify credentials in `database.py`

### FastF1 Cache

FastF1 will create a `cache` directory to store downloaded data. This is normal and improves performance.

## Next Steps

After the backend is running successfully, proceed to Phase 2: Frontend Development.
