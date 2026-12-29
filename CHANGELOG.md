# Changelog — Hyderabad Digital Twin

## v1.1.0 (2026-12-29)
- Added Urban Planning (`/api/v1/planning/*`), Sustainability (`/api/v1/sustainability/*`), Microclimate (`/api/v1/microclimate/*`), Insights (`/api/v1/insights/*`), Explainable AI (`/api/v1/models/explain`), and SQLite Health Diagnostics (`/api/v1/admin/db-diagnostics`).
- Integrated `AlertsView`, `CompareView`, `ForecastView`, `ExplainabilityView`, `AdvisorsView`, `PlanningView`, `DbDiagnosticsView`, and `AuthModal` into React control center.
- Added 20+ modular smart-city simulation/advisory services and comprehensive pytest + Vitest suites.

## v1.0.0 (2026-12-29)
- Initial cloud-only release with FastAPI, SQLite-only WAL database (12 normalized tables), 4 Scikit-learn ML models, Three.js 3D twin, OpenStreetMap (Leaflet), WebSocket telemetry, and GitHub Actions CI.
