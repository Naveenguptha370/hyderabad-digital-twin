"""Emergency incident simulation and Dijkstra shortest-ETA routing endpoints."""

from __future__ import annotations

import json

from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_client_ip, get_optional_user
from app.models.operations import EmergencyIncident
from app.models.spatial import CityZone, Location
from app.schemas import EmergencyCreateRequest, EmergencyRouteRequest
from app.services.audit import record_audit_log
from app.services.routing import compute_shortest_route
from app.services.snapshot import get_city_snapshot

router = APIRouter(prefix="/emergency", tags=["Emergency Response"])


@router.get("/incidents")
def list_incidents(db: Session = Depends(get_db)):
    rows = (
        db.query(EmergencyIncident)
        .order_by(desc(EmergencyIncident.created_at))
        .limit(50)
        .all()
    )
    stations = (
        db.query(Location)
        .filter(Location.location_type.in_(["hospital", "fire_station", "police_station"]))
        .all()
    )
    return {
        "data_source": "SIMULATED",
        "incidents": [
            {
                "id": r.id,
                "zone_id": r.zone_id,
                "incident_type": r.incident_type,
                "severity": r.severity,
                "title": r.title,
                "latitude": r.latitude,
                "longitude": r.longitude,
                "status": r.status,
                "assigned_unit": r.assigned_unit,
                "eta_minutes": r.eta_minutes,
                "route": json.loads(r.route_json or "[]"),
                "data_source": r.data_source,
                "created_at": r.created_at.isoformat(),
            }
            for r in rows
        ],
        "stations": [
            {
                "id": s.id,
                "zone_id": s.zone_id,
                "name": s.name,
                "location_type": s.location_type,
                "latitude": s.latitude,
                "longitude": s.longitude,
                "capacity": s.capacity,
                "status": s.status,
            }
            for s in stations
        ],
    }


@router.post("/incidents", status_code=status.HTTP_201_CREATED)
def create_incident(
    payload: EmergencyCreateRequest,
    request: Request,
    db: Session = Depends(get_db),
    user=Depends(get_optional_user),
):
    zone = db.query(CityZone).filter(CityZone.id == payload.zone_id).first()
    if zone is None:
        raise HTTPException(status_code=404, detail="City zone not found.")

    snapshot = get_city_snapshot(db)
    cong_map = {z["code"]: z["traffic"]["congestion_index"] for z in snapshot["zones"]}
    unit_origin = "SECN" if zone.code not in {"SECN"} else "BANJ"
    route = compute_shortest_route(
        unit_origin,
        zone.code,
        blocked_zones=payload.blocked_zones,
        congestion_map=cong_map,
    )
    incident = EmergencyIncident(
        zone_id=zone.id,
        incident_type=payload.incident_type,
        severity=payload.severity,
        title=payload.title,
        latitude=zone.latitude,
        longitude=zone.longitude,
        status="active",
        assigned_unit=f"{unit_origin} Rapid Response Unit",
        eta_minutes=route["priority_eta_minutes"] if route["reachable"] else 99.0,
        route_json=json.dumps(route["waypoints"]),
        data_source="SIMULATED",
    )
    db.add(incident)
    db.commit()
    db.refresh(incident)
    record_audit_log(
        db,
        user_email=user.email if user else "anonymous",
        action="emergency.create",
        resource="/api/v1/emergency/incidents",
        method="POST",
        status_code=201,
        client_ip=get_client_ip(request),
        details=f"incident_id={incident.id} zone={zone.code}",
    )
    return {
        "id": incident.id,
        "zone_code": zone.code,
        "status": incident.status,
        "assigned_unit": incident.assigned_unit,
        "route": route,
        "data_source": "SIMULATED",
    }


@router.post("/route")
def calculate_route(payload: EmergencyRouteRequest, db: Session = Depends(get_db)):
    snapshot = get_city_snapshot(db)
    cong_map = {z["code"]: z["traffic"]["congestion_index"] for z in snapshot["zones"]}
    try:
        return compute_shortest_route(
            payload.origin_zone,
            payload.destination_zone,
            blocked_zones=payload.blocked_zones,
            congestion_map=cong_map,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
