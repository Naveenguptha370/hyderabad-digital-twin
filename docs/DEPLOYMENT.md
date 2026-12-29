# Deployment Guide — Hyderabad Digital Twin

## Database Requirement
**SQLite ONLY.** Store the DB file on persistent storage (`SQLITE_DB_PATH`). Back up regularly with `python -m scripts.backup_db` (uses SQLite's hot online backup API).

## Backend Startup
```bash
cd backend
pip install -r requirements.txt
PYTHONPATH=. python -m scripts.seed_db
PYTHONPATH=. python -m scripts.train_models
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Frontend Build
```bash
cd frontend
npm install
npm run build
```

## Required Production Overrides
- Set a strong random `SECRET_KEY` (32+ chars).
- Restrict `CORS_ORIGINS` to your deployed frontend origin.
- Run behind HTTPS termination for secure JWT and WebSocket (`wss://`) traffic.
