"""Hyderabad city zone and landmark/station spatial models."""

from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import DateTime, Float, ForeignKey, Index, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class CityZone(Base):
    __tablename__ = "city_zones"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    code: Mapped[str] = mapped_column(String(32), unique=True, index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    category: Mapped[str] = mapped_column(String(48), nullable=False, index=True)
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)
    grid_x: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    grid_z: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    area_sqkm: Mapped[float] = mapped_column(Float, nullable=False)
    population: Mapped[int] = mapped_column(Integer, nullable=False)
    elevation_m: Mapped[float] = mapped_column(Float, nullable=False)
    drainage_capacity: Mapped[float] = mapped_column(Float, nullable=False)
    road_density: Mapped[float] = mapped_column(Float, nullable=False)
    green_cover_pct: Mapped[float] = mapped_column(Float, nullable=False, default=18.0)
    base_energy_mw: Mapped[float] = mapped_column(Float, nullable=False, default=120.0)
    building_height_m: Mapped[float] = mapped_column(Float, nullable=False, default=24.0)

    locations: Mapped[list["Location"]] = relationship(
        back_populates="zone", cascade="all, delete-orphan"
    )


class Location(Base):
    __tablename__ = "locations"
    __table_args__ = (Index("ix_locations_zone_type", "zone_id", "location_type"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    zone_id: Mapped[int] = mapped_column(
        ForeignKey("city_zones.id", ondelete="CASCADE"), nullable=False, index=True
    )
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    location_type: Mapped[str] = mapped_column(String(48), nullable=False, index=True)
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)
    capacity: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="operational")
    description: Mapped[str] = mapped_column(String(400), nullable=False, default="")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    zone: Mapped[CityZone] = relationship(back_populates="locations")
