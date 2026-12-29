# System Architecture — Hyderabad Digital Twin

## 1. Requirements Analysis
The platform delivers a full-stack digital twin for Hyderabad allowing operators and urban planners to monitor conditions, inspect spatial risks in 3D and 2D (OpenStreetMap), run genuine Scikit-learn forecasts with uncertainty bounds, simulate multi-variable urban scenarios, and query an AI City Assistant that distinguishes `REAL`, `SIMULATED`, and `PREDICTED` data.

**Non-negotiable constraint:** SQLite is the **only** persistent database. No PostgreSQL, MongoDB, MySQL, Redis, Firebase, Supabase, or paid APIs are used.

## 2. High-Level Architecture

```text
[ React + Tailwind + Three.js + Leaflet (OSM) + Recharts ]
                 | REST API (JSON) + WebSockets (/ws/telemetry)
                 v
[ FastAPI Backend: Auth/RBAC, Rate Limiter, Audit Logger, Routers ]
                 |                    |                    |
                 v                    v                    v
       [ Simulation Engine ]   [ Scikit-learn ML ]   [ AI City Assistant ]
                 \                    |                    /
                  v                   v                   v
            [ SQLAlchemy 2.0 ORM -> SQLite (WAL mode, FK ON) ]
```

## 3. SQLite Database Architecture
All 12 normalized tables live in a single SQLite file with `PRAGMA foreign_keys=ON` and `PRAGMA journal_mode=WAL`:
1. `users` — accounts, PBKDF2-SHA256 hashed passwords, roles (`admin`, `analyst`, `viewer`), active status.
2. `city_zones` — Hyderabad zones with bounding centers, population, elevation, drainage capacity, area, and road density.
3. `locations` — landmarks, intersections, emergency stations (hospital, fire, police), sensors.
4. `traffic_records` — vehicle counts, average speed, congestion index, incident flag, `is_simulated` flag.
5. `rainfall_records` — rainfall mm/hr, cumulative 6h, drainage load ratio, waterlogging depth cm.
6. `pollution_records` — PM2.5, PM10, NO2, CO, computed AQI, wind speed.
7. `energy_records` — load MW, peak capacity MW, solar contribution MW, renewable ratio.
8. `emergency_incidents` — incident type, severity, coordinates, status, assigned unit, ETA minutes.
9. `predictions` — model name, target metric, zone, predicted value, uncertainty/std, confidence, `data_source='PREDICTED'`.
10. `simulation_scenarios` — named what-if inputs (rainfall, vehicle, population, energy, emission multipliers).
11. `simulation_results` — baseline vs modified vs predicted outputs, delta percentages, risk score, per-zone JSON breakdown.
12. `audit_logs` — actor, action, resource, status code, client IP, timestamp, metadata.

**Backup strategy:** `backend/scripts/backup_db.py` uses SQLite's online `Connection.backup()` API so consistent snapshots can be created without stopping the server.

## 4. Technical Limitations
- **Synthetic baseline data:** Live municipal APIs (GHMC/TSPCB/traffic feeds) are not bundled; deterministic synthetic datasets represent realistic Hyderabad patterns and are explicitly marked `SIMULATED`.
- **Single-writer SQLite:** WAL mode supports concurrent reads cleanly, though extremely high multi-node write throughput would eventually require explicit approval for a server DB.
- **OpenStreetMap tile access:** Public OSM tiles require internet connectivity in the browser; the Three.js 3D twin operates fully offline.
- **In-process rate limiter & WebSocket broadcaster:** Designed cleanly without Redis to obey the SQLite-only rule.
