# SQLite Database Schema — Hyderabad Digital Twin

> **Policy:** SQLite is the **exclusive** persistent database. WAL mode, `PRAGMA foreign_keys=ON`, `PRAGMA synchronous=NORMAL`, and `PRAGMA busy_timeout=5000` are enabled on every connection.

## Normalized Tables (12)
1. `users` — accounts, PBKDF2-SHA256 hashes, RBAC roles.
2. `city_zones` — spatial metadata for 12 Hyderabad zones.
3. `locations` — landmarks, hospitals, fire/police stations, sensors.
4. `traffic_records` — vehicle counts, speed, congestion index, `data_source`.
5. `rainfall_records` — rainfall, 6h cumulative, drainage load, waterlogging depth, risk.
6. `pollution_records` — PM2.5, PM10, NO2, CO, AQI, wind, temperature.
7. `energy_records` — demand MW, peak capacity, solar MW, renewable ratio, load factor.
8. `emergency_incidents` — simulated incidents, assigned unit, ETA, route waypoints.
9. `predictions` — ML outputs, uncertainty std, confidence, horizon hours.
10. `simulation_scenarios` — named multi-variable scenario inputs.
11. `simulation_results` — baseline vs predicted JSON, deltas, risk score.
12. `audit_logs` — actor, action, resource, method, status, client IP, timestamp.

## Backup & Integrity
```bash
PYTHONPATH=backend python -m scripts.seed_db
PYTHONPATH=backend python -m scripts.backup_db
```
