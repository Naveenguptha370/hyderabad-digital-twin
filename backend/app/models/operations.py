"""Operations models: emergency incidents, ML predictions, simulations, and audit logs."""

from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import DateTime, Float, ForeignKey, Index, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class EmergencyIncident(Base):
    __tablename__ = "emergency_incidents"
    __table_args__ = (Index("ix_emergency_status_sev", "status", "severity"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    zone_id: Mapped[int] = mapped_column(
        ForeignKey("city_zones.id", ondelete="CASCADE"), nullable=False, index=True
    )
    incident_type: Mapped[str] = mapped_column(String(48), nullable=False, index=True)
    severity: Mapped[str] = mapped_column(String(24), nullable=False, default="medium")
    title: Mapped[str] = mapped_column(String(180), nullable=False)
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)
    status: Mapped[str] = mapped_column(String(24), nullable=False, default="active")
    assigned_unit: Mapped[str] = mapped_column(String(120), nullable=False, default="pending")
    eta_minutes: Mapped[float] = mapped_column(Float, nullable=False, default=12.0)
    route_json: Mapped[str] = mapped_column(Text, nullable=False, default="[]")
    data_source: Mapped[str] = mapped_column(String(24), nullable=False, default="SIMULATED")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )


class Prediction(Base):
    __tablename__ = "predictions"
    __table_args__ = (Index("ix_predictions_zone_target", "zone_id", "target_metric"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    zone_id: Mapped[int] = mapped_column(
        ForeignKey("city_zones.id", ondelete="CASCADE"), nullable=False, index=True
    )
    model_name: Mapped[str] = mapped_column(String(80), nullable=False, index=True)
    target_metric: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    horizon_hours: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    predicted_value: Mapped[float] = mapped_column(Float, nullable=False)
    uncertainty_std: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    confidence: Mapped[float] = mapped_column(Float, nullable=False, default=0.8)
    risk_level: Mapped[str] = mapped_column(String(24), nullable=False, default="low")
    data_source: Mapped[str] = mapped_column(String(24), nullable=False, default="PREDICTED")
    metadata_json: Mapped[str] = mapped_column(Text, nullable=False, default="{}")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), index=True
    )


class SimulationScenario(Base):
    __tablename__ = "simulation_scenarios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(140), nullable=False)
    description: Mapped[str] = mapped_column(String(500), nullable=False, default="")
    created_by: Mapped[int | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True
    )
    rainfall_multiplier: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)
    vehicle_multiplier: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)
    population_multiplier: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)
    energy_multiplier: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)
    emission_multiplier: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    results: Mapped[list["SimulationResult"]] = relationship(
        back_populates="scenario", cascade="all, delete-orphan"
    )


class SimulationResult(Base):
    __tablename__ = "simulation_results"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    scenario_id: Mapped[int] = mapped_column(
        ForeignKey("simulation_scenarios.id", ondelete="CASCADE"), nullable=False, index=True
    )
    baseline_json: Mapped[str] = mapped_column(Text, nullable=False)
    predicted_json: Mapped[str] = mapped_column(Text, nullable=False)
    deltas_json: Mapped[str] = mapped_column(Text, nullable=False)
    zone_impacts_json: Mapped[str] = mapped_column(Text, nullable=False)
    overall_risk_score: Mapped[float] = mapped_column(Float, nullable=False)
    risk_grade: Mapped[str] = mapped_column(String(24), nullable=False)
    data_source: Mapped[str] = mapped_column(String(24), nullable=False, default="PREDICTED")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    scenario: Mapped[SimulationScenario] = relationship(back_populates="results")


class AuditLog(Base):
    __tablename__ = "audit_logs"
    __table_args__ = (Index("ix_audit_action_time", "action", "created_at"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_email: Mapped[str] = mapped_column(String(255), nullable=False, default="anonymous")
    action: Mapped[str] = mapped_column(String(120), nullable=False, index=True)
    resource: Mapped[str] = mapped_column(String(200), nullable=False)
    method: Mapped[str] = mapped_column(String(12), nullable=False, default="GET")
    status_code: Mapped[int] = mapped_column(Integer, nullable=False, default=200)
    client_ip: Mapped[str] = mapped_column(String(64), nullable=False, default="unknown")
    details: Mapped[str] = mapped_column(Text, nullable=False, default="")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), index=True
    )
