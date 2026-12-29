"""Audit logging helper persisted exclusively in SQLite."""

from __future__ import annotations

from sqlalchemy.orm import Session

from app.models.operations import AuditLog


def record_audit_log(
    db: Session,
    *,
    user_email: str,
    action: str,
    resource: str,
    method: str = "GET",
    status_code: int = 200,
    client_ip: str = "unknown",
    details: str = "",
) -> AuditLog:
    entry = AuditLog(
        user_email=user_email,
        action=action,
        resource=resource,
        method=method,
        status_code=status_code,
        client_ip=client_ip,
        details=details[:2000],
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry
