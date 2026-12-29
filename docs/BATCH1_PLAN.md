# Batch 1 Architecture & PR Plan — Hyderabad Digital Twin

## Repository Stack (Strict)
- **Frontend:** React 18, Vite, Tailwind CSS, Three.js, OpenStreetMap (Leaflet), Recharts
- **Backend:** Python 3.12, FastAPI, SQLAlchemy 2.0, WebSockets, Pydantic v2
- **Database:** **SQLite ONLY** (WAL mode, `foreign_keys=ON`, `busy_timeout=5000`, online backup API)
- **AI/ML:** Scikit-learn (`RandomForestRegressor`, `GradientBoostingClassifier`)
- **CI/CD:** GitHub Actions (`.github/workflows/ci.yml`)

## Branching Workflow
- `main`: stable production-ready branch (never pushed to directly after Batch 1)
- `develop`: integration branch created from `main`
- `chore/*`, `feat/*`, `perf/*`, `test/*`, `docs/*`: feature branches targeting `develop`

## Batch 1 Pull Requests (Awaiting Review)
1. **CI/CD Upgrades** — run CI on `main` & `develop`, Node 22, and SQLite `PRAGMA integrity_check` verification.
2. **SQLite Diagnostics & Backup Verification** — service module and pytest coverage for WAL/integrity/row-count diagnostics.
3. **Architecture & Branching Guide** — document Batch 1 plan and strict SQLite-only smart-city scope.
