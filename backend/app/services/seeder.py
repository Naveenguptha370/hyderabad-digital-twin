"""Idempotent SQLite database seeder for Hyderabad zones, stations, users, and history."""

from __future__ import annotations

from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.ml.data_generator import (
    HYDERABAD_LOCATIONS,
    HYDERABAD_ZONES,
    generate_zone_timeseries,
)
from app.models.operations import EmergencyIncident
from app.models.spatial import CityZone, Location
from app.models.telemetry import EnergyRecord, PollutionRecord, RainfallRecord, TrafficRecord
from app.models.user import User


def seed_database(db: Session, hours: int = 48) -> dict[str, int]:
    """Seed zones, locations, default demo accounts, and simulated telemetry if missing."""
    counts = {"zones": 0, "locations": 0, "users": 0, "records": 0, "incidents": 0}

    # Default users (clearly demo accounts with PBKDF2-hashed passwords)
    default_users = [
        ("admin@hyderabaddt.local", "City Control Admin", "Admin@Hyd2026!", "admin"),
        ("analyst@hyderabaddt.local", "Urban Planner Analyst", "Analyst@Hyd2026!", "analyst"),
        ("viewer@hyderabaddt.local", "Public Observer", "Viewer@Hyd2026!", "viewer"),
    ]
    for email, name, pw, role in default_users:
        if not db.query(User).filter(User.email == email).first():
            db.add(User(email=email, full_name=name, password_hash=hash_password(pw), role=role))
            counts["users"] += 1
    db.commit()

    zone_map: dict[str, CityZone] = {}
    for z in HYDERABAD_ZONES:
        existing = db.query(CityZone).filter(CityZone.code == z["code"]).first()
        if existing is None:
            existing = CityZone(**z)
            db.add(existing)
            db.flush()
            counts["zones"] += 1
        zone_map[z["code"]] = existing
    db.commit()

    if db.query(Location).count() == 0:
        for loc in HYDERABAD_LOCATIONS:
            zone = zone_map[loc["zone_code"]]
            db.add(
                Location(
                    zone_id=zone.id,
                    name=loc["name"],
                    location_type=loc["location_type"],
                    latitude=loc["latitude"],
                    longitude=loc["longitude"],
                    capacity=loc["capacity"],
                    description=loc["description"],
                )
            )
            counts["locations"] += 1
        db.commit()

    if db.query(TrafficRecord).count() == 0:
        for z in HYDERABAD_ZONES:
            zone = zone_map[z["code"]]
            series = generate_zone_timeseries(z, hours=hours, seed=42)
            for row in series["traffic"]:
                db.add(TrafficRecord(zone_id=zone.id, **row))
                counts["records"] += 1
            for row in series["rainfall"]:
                db.add(RainfallRecord(zone_id=zone.id, **row))
                counts["records"] += 1
            for row in series["pollution"]:
                db.add(PollutionRecord(zone_id=zone.id, **row))
                counts["records"] += 1
            for row in series["energy"]:
                db.add(EnergyRecord(zone_id=zone.id, **row))
                counts["records"] += 1
        db.commit()

    if db.query(EmergencyIncident).count() == 0:
        seed_incidents = [
            ("BEGM", "flood_rescue", "high", "Culvert waterlogging near Begumpet underpass", "Secunderabad Fire Depot", 9.5),
            ("HITEC", "traffic_accident", "medium", "Multi-vehicle slowdown at Cyber Towers junction", "Banjara Hills Traffic Control", 11.2),
            ("CHAR", "medical", "high", "Heatwave medical dispatch near Charminar bazaar", "Osmania General Hospital", 6.8),
        ]
        for code, inc_type, sev, title, unit, eta in seed_incidents:
            zone = zone_map[code]
            db.add(
                EmergencyIncident(
                    zone_id=zone.id,
                    incident_type=inc_type,
                    severity=sev,
                    title=title,
                    latitude=zone.latitude,
                    longitude=zone.longitude,
                    status="active",
                    assigned_unit=unit,
                    eta_minutes=eta,
                    route_json="[]",
                    data_source="SIMULATED",
                )
            )
            counts["incidents"] += 1
        db.commit()

    return counts
