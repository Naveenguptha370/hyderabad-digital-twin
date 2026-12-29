# Contributing to Hyderabad Digital Twin

## Branching Strategy
- `main` — stable production-ready branch (never push directly).
- `develop` — integration branch.
- `feat/*`, `fix/*`, `test/*`, `docs/*`, `chore/*` — task branches targeting `develop`.

## Commit Style
Use Conventional Commits (`feat:`, `fix:`, `test:`, `docs:`, `perf:`, `chore:`).

## Mandatory Constraints
1. **SQLite ONLY** — never introduce PostgreSQL, MySQL, MongoDB, Firebase, Supabase, or Redis.
2. Clearly label data provenance (`SIMULATED`, `PREDICTED`, or `REAL`).
3. Keep all backend (`pytest tests/backend -v`) and frontend (`npm test && npm run build`) checks green in GitHub Actions.
