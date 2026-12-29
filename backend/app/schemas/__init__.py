"""Pydantic v2 request and response schemas for Hyderabad Digital Twin."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserRegisterRequest(BaseModel):
    email: EmailStr
    full_name: str = Field(min_length=2, max_length=120)
    password: str = Field(min_length=8, max_length=128)
    role: str = Field(default="analyst", pattern="^(admin|analyst|viewer)$")


class UserLoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email: str
    full_name: str
    role: str
    is_active: bool
    created_at: datetime


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


class ZoneResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    code: str
    name: str
    category: str
    latitude: float
    longitude: float
    grid_x: float
    grid_z: float
    area_sqkm: float
    population: int
    elevation_m: float
    drainage_capacity: float
    road_density: float
    green_cover_pct: float
    base_energy_mw: float
    building_height_m: float


class LocationCreateRequest(BaseModel):
    zone_id: int
    name: str = Field(min_length=2, max_length=160)
    location_type: str = Field(min_length=2, max_length=48)
    latitude: float = Field(ge=17.1, le=17.8)
    longitude: float = Field(ge=78.1, le=78.9)
    capacity: int = Field(default=1, ge=1)
    status: str = Field(default="operational", max_length=32)
    description: str = Field(default="", max_length=400)


class LocationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    zone_id: int
    name: str
    location_type: str
    latitude: float
    longitude: float
    capacity: int
    status: str
    description: str


class EmergencyCreateRequest(BaseModel):
    zone_id: int
    incident_type: str = Field(pattern="^(fire|medical|flood_rescue|traffic_accident|power_outage)$")
    severity: str = Field(default="high", pattern="^(low|medium|high|critical)$")
    title: str = Field(min_length=3, max_length=180)
    blocked_zones: list[str] = Field(default_factory=list)


class EmergencyRouteRequest(BaseModel):
    origin_zone: str = Field(min_length=2, max_length=32)
    destination_zone: str = Field(min_length=2, max_length=32)
    blocked_zones: list[str] = Field(default_factory=list)


class SimulationRunRequest(BaseModel):
    name: str = Field(default="Custom Scenario", min_length=2, max_length=140)
    description: str = Field(default="", max_length=500)
    rainfall_multiplier: float = Field(default=1.0, ge=0.0, le=5.0)
    vehicle_multiplier: float = Field(default=1.0, ge=0.2, le=3.0)
    population_multiplier: float = Field(default=1.0, ge=0.5, le=2.5)
    energy_multiplier: float = Field(default=1.0, ge=0.3, le=3.0)
    emission_multiplier: float = Field(default=1.0, ge=0.2, le=3.0)
    save: bool = True


class AssistantQueryRequest(BaseModel):
    question: str = Field(min_length=2, max_length=800)


class AssistantQueryResponse(BaseModel):
    question: str
    answer: str
    data_sources: list[str]
    provenance_note: str
    highlights: list[dict[str, Any]]
    suggested_followups: list[str]
    timestamp: datetime


class PredictionRequest(BaseModel):
    zone_code: str = Field(min_length=2, max_length=32)
    horizon_hours: int = Field(default=1, ge=1, le=48)
    rainfall_mm_hr: float | None = Field(default=None, ge=0.0, le=200.0)
    vehicle_multiplier: float = Field(default=1.0, ge=0.2, le=3.0)
    temperature_c: float | None = Field(default=None, ge=5.0, le=50.0)
