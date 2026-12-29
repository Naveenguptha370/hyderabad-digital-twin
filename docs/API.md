# API Reference — Hyderabad Digital Twin

Base prefix: `/api/v1` · WebSocket: `/ws/telemetry`

## Core & Spatial
- `GET /health` — service health, SQLite schema version, ML readiness.
- `GET /snapshot` — latest city-wide telemetry snapshot (`data_source: "SIMULATED"`).
- `GET /zones` — list all 12 Hyderabad zones.
- `GET /zones/{zone_code}` — single zone metadata.
- `GET /zones-compare?codes=HITEC,CHAR` — side-by-side zone comparison.
- `GET /locations` / `POST /locations` — landmarks, hospitals, fire/police stations, sensors (RBAC for write).

## Auth & Security
- `POST /auth/register` — create account (`pbkdf2_sha256` hash).
- `POST /auth/login` — obtain JWT bearer token.
- `GET /auth/me` — authenticated user profile.
- `GET /admin/audit-logs` — RBAC (`admin`/`analyst`) audit history.
- `GET /admin/db-diagnostics` — RBAC (`admin`/`analyst`) SQLite WAL/integrity/row-count report.

## Domain Telemetry & Exports
- `GET /traffic`, `GET /flood`, `GET /pollution`, `GET /energy`
- `GET /alerts?severity=&domain=` — threshold alerts.
- `GET /exports/{domain}.csv` — RFC-4180 CSV export.

## Emergency, ML, Simulations & Assistant
- `GET /emergency/incidents`, `POST /emergency/incidents`, `POST /emergency/route` (Dijkstra + detours)
- `GET /models/status`, `POST /models/retrain` (RBAC), `GET /models/explain` (feature importances)
- `POST /predictions/forecast` (`data_source: "PREDICTED"`, uncertainty + confidence)
- `GET /advisors/energy`, `GET /advisors/flood`
- `POST /simulations/run`, `GET /simulations/history`
- `POST /assistant/query` — grounded conversational assistant with provenance tags.
