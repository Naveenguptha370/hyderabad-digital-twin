"""Telemetry models for traffic, rainfall, pollution, and energy (SQLite)."""

from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Index, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class TrafficRecord(Base):
    __tablename__ = "traffic_records"
    __table_args__ = (Index("ix_traffic_zone_time", "zone_id", "recorded_at"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    zone_id: Mapped[int] = mapped_column(
        ForeignKey("city_zones.id", ondelete="CASCADE"), nullable=False, index=True
    )
    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), index=True
    )
    vehicle_count: Mapped[int] = mapped_column(Integer, nullable=False)
    avg_speed_kmph: Mapped[float] = mapped_column(Float, nullable=False)
    congestion_index: Mapped[float] = mapped_column(Float, nullable=False)
    incident_flag: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    is_simulated: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    data_source: Mapped[str] = mapped_column(String(24), default="SIMULATED", nullable=False)


class RainfallRecord(Base):
    __tablename__ = "rainfall_records"
    __table_args__ = (Index("ix_rainfall_zone_time", "zone_id", "recorded_at"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    zone_id: Mapped[int] = mapped_column(
        ForeignKey("city_zones.id", ondelete="CASCADE"), nullable=False, index=True
    )
    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), index=True
    )
    rainfall_mm_hr: Mapped[float] = mapped_column(Float, nullable=False)
    cumulative_6h_mm: Mapped[float] = mapped_column(Float, nullable=False)
    drainage_load_ratio: Mapped[float] = mapped_column(Float, nullable=False)
    waterlogging_depth_cm: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    flood_risk_level: Mapped[str] = mapped_column(String(24), nullable=False, default="low")
    is_simulated: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    data_source: Mapped[str] = mapped_column(String(24), default="SIMULATED", nullable=False)


class PollutionRecord(Base):
    __tablename__ = "pollution_records"
    __table_args__ = (Index("ix_pollution_zone_time", "zone_id", "recorded_at"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    zone_id: Mapped[int] = mapped_column(
        ForeignKey("city_zones.id", ondelete="CASCADE"), nullable=False, index=True
    )
    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), index=True
    )
    pm25: Mapped[float] = mapped_column(Float, nullable=False)
    pm10: Mapped[float] = mapped_column(Float, nullable=False)
    no2: Mapped[float] = mapped_column(Float, nullable=False)
    co_ppm: Mapped[float] = mapped_column(Float, nullable=False, default=0.8)
    aqi: Mapped[float] = mapped_column(Float, nullable=False)
    wind_speed_kmph: Mapped[float] = mapped_column(Float, nullable=False, default=10.0)
    temperature_c: Mapped[float] = mapped_column(Float, nullable=False, default=29.0)
    is_simulated: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    data_source: Mapped[str] = mapped_column(String(24), default="SIMULATED", nullable=False)


class EnergyRecord(Base):
    __tablename__ = "energy_records"
    __table_args__ = (Index("ix_energy_zone_time", "zone_id", "recorded_at"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    zone_id: Mapped[int] = mapped_column(
        ForeignKey("city_zones.id", ondelete="CASCADE"), nullable=False, index=True
    )
    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), index=True
    )
    demand_mw: Mapped[float] = mapped_column(Float, nullable=False)
    peak_capacity_mw: Mapped[float] = mapped_column(Float, nullable=False)
    solar_mw: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    renewable_ratio: Mapped[float] = mapped_column(Float, nullable=False, default=0.18)
    load_factor: Mapped[float] = mapped_column(Float, nullable=False, default=0.65)
    is_simulated: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    data_source: Mapped[str] = mapped_column(String(24), default="SIMULATED", nullable=False)
