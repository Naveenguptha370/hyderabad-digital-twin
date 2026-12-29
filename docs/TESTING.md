# Testing Guide — Hyderabad Digital Twin

## Backend (`pytest`)
```bash
pytest tests/backend -v
```
Tests run against an isolated temporary SQLite database with `WAL`, `PRAGMA foreign_keys=ON`, and `PRAGMA busy_timeout=5000`.

## Frontend (`Vitest`)
```bash
cd frontend
npm test
npm run build
```

## CI Verification
Every push and pull request targeting `main` or `develop` runs `.github/workflows/ci.yml`:
1. Python compile check + full pytest suite + SQLite seed/backup/`PRAGMA integrity_check`.
2. Node.js 22 Vitest unit tests + Vite production bundle build.
