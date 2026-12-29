# Hyderabad Digital Twin — Roadmap Status

## Completed Modules (Merged to `main` with Green CI)
- **Database:** Exclusive SQLite (WAL, `foreign_keys=ON`, `busy_timeout=5000`, online backup, `PRAGMA integrity_check`), 12 normalized tables.
- **Core API & Security:** PBKDF2-SHA256 auth, JWT, RBAC, sliding-window rate limiter, audit logging, WebSocket `/ws/telemetry`.
- **AI / ML:** 4 Scikit-learn models (Traffic, Flood, Pollution, Energy), uncertainty std, k-fold CV, Explainable AI feature importances, Z-score anomaly detection.
- **Urban Planning & Advisors:** UHI index, green corridors, EV charging demand, transit modal-shift, drainage upgrade ROI, water/waste/noise/walkability/carbon/resilience services.
- **Control Center UI:** Three.js 3D twin, OpenStreetMap (Leaflet), Recharts dashboards, Alerts, Zone Compare, ML Forecaster, Explainability, Advisors, Scenario Lab, AI City Assistant, Auth Modal, SQLite Health tab.
- **Docs & CI:** `API.md`, `DATABASE.md`, `ML_METHODOLOGY.md`, `DEPLOYMENT.md`, `SECURITY.md`, `CONTRIBUTING.md`, GitHub Actions CI.

## Future Real-World Integrations
- Optional municipal sensor connectors (TSPCB, GHMC, live traffic feeds) labeled `REAL`.
- Alembic versioned migration scripts for schema evolution beyond v1.
