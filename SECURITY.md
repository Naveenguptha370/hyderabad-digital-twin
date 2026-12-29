# Security Policy — Hyderabad Digital Twin

## Implemented Defensive Controls
- **Password Hashing:** Salted `PBKDF2-HMAC-SHA256` (120,000 iterations) with constant-time `hmac.compare_digest`.
- **Authentication & RBAC:** Signed JWT bearer tokens (`admin`, `analyst`, `viewer`) enforced on privileged routes (`/locations`, `/models/retrain`, `/admin/audit-logs`, `/admin/db-diagnostics`).
- **Rate Limiting:** Thread-safe in-process sliding-window limiter (no external Redis dependency).
- **Database Hardening:** Exclusive **SQLite** with `PRAGMA foreign_keys=ON`, `WAL`, `busy_timeout=5000`, and parameterized SQLAlchemy queries.
- **Audit Trail:** Mutating operations and assistant queries recorded in SQLite `audit_logs`.

## Reporting Vulnerabilities
Do not open public issues with credentials or exploit payloads. Report privately to the repository maintainer.
