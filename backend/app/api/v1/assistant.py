"""Conversational AI City Assistant and audit log endpoints."""

from __future__ import annotations

from fastapi import APIRouter, Depends, Request
from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_client_ip, get_optional_user, require_roles
from app.models.operations import AuditLog
from app.schemas import AssistantQueryRequest, AssistantQueryResponse
from app.services.assistant import answer_city_question
from app.services.audit import record_audit_log

router = APIRouter(tags=["Assistant & Audit"])


@router.post("/assistant/query", response_model=AssistantQueryResponse)
def query_assistant(
    payload: AssistantQueryRequest,
    request: Request,
    db: Session = Depends(get_db),
    user=Depends(get_optional_user),
):
    response = answer_city_question(db, payload.question)
    record_audit_log(
        db,
        user_email=user.email if user else "anonymous",
        action="assistant.query",
        resource="/api/v1/assistant/query",
        method="POST",
        status_code=200,
        client_ip=get_client_ip(request),
        details=payload.question[:200],
    )
    return response


@router.get("/admin/audit-logs")
def get_audit_logs(
    limit: int = 50,
    db: Session = Depends(get_db),
    _user=Depends(require_roles("admin", "analyst")),
):
    rows = db.query(AuditLog).order_by(desc(AuditLog.created_at)).limit(min(200, max(1, limit))).all()
    return {
        "items": [
            {
                "id": r.id,
                "user_email": r.user_email,
                "action": r.action,
                "resource": r.resource,
                "method": r.method,
                "status_code": r.status_code,
                "client_ip": r.client_ip,
                "details": r.details,
                "created_at": r.created_at.isoformat(),
            }
            for r in rows
        ]
    }
