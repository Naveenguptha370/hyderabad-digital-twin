"""Deterministic synthetic dataset generator for Hyderabad Digital Twin.

All generated records are explicitly labeled `is_simulated=True` and
`data_source='SIMULATED'` so they are never confused with live sensor feeds.
"""

from __future__ import annotations

import math
from datetime import datetime, timedelta, timezone
from typing import Any

import numpy as np

HYDERABAD_ZONES: list[dict[str, Any]] = [
    {"code": "HITEC", "name": "HITEC City", "category": "IT Corridor", "latitude": 17.4435, "longitude": 78.3772, "grid_x": -18.0, "grid_z": -10.0, "area_sqkm": 11.4, "population": 215000, "elevation_m": 562.0, "drainage_capacity": 0.68, "road_density": 0.88, "green_cover_pct": 14.0, "base_energy_mw": 240.0, "building_height_m": 62.0},
    {"code": "GACH", "name": "Gachibowli", "category": "IT & Financial", "latitude": 17.4401, "longitude": 78.3489, "grid_x": -26.0, "grid_z": -8.0, "area_sqkm": 15.2, "population": 195000, "elevation_m": 570.0, "drainage_capacity": 0.72, "road_density": 0.82, "green_cover_pct": 21.0, "base_energy_mw": 225.0, "building_height_m": 58.0},
    {"code": "MADH", "name": "Madhapur", "category": "Mixed Urban", "latitude": 17.4483, "longitude": 78.3915, "grid_x": -12.0, "grid_z": -11.0, "area_sqkm": 8.6, "population": 182000, "elevation_m": 556.0, "drainage_capacity": 0.58, "road_density": 0.90, "green_cover_pct": 12.0, "base_energy_mw": 190.0, "building_height_m": 44.0},
    {"code": "JUBI", "name": "Jubilee Hills", "category": "Residential Premium", "latitude": 17.4326, "longitude": 78.4071, "grid_x": -7.0, "grid_z": -5.0, "area_sqkm": 10.5, "population": 124000, "elevation_m": 582.0, "drainage_capacity": 0.76, "road_density": 0.74, "green_cover_pct": 32.0, "base_energy_mw": 145.0, "building_height_m": 26.0},
    {"code": "BANJ", "name": "Banjara Hills", "category": "Commercial & Residential", "latitude": 17.4126, "longitude": 78.4482, "grid_x": 0.0, "grid_z": -2.0, "area_sqkm": 12.1, "population": 168000, "elevation_m": 575.0, "drainage_capacity": 0.70, "road_density": 0.84, "green_cover_pct": 24.0, "base_energy_mw": 175.0, "building_height_m": 34.0},
    {"code": "BEGM", "name": "Begumpet", "category": "Transit & Commercial", "latitude": 17.4447, "longitude": 78.4664, "grid_x": 5.0, "grid_z": -10.0, "area_sqkm": 7.8, "population": 154000, "elevation_m": 528.0, "drainage_capacity": 0.48, "road_density": 0.91, "green_cover_pct": 15.0, "base_energy_mw": 162.0, "building_height_m": 30.0},
    {"code": "HUSS", "name": "Hussain Sagar", "category": "Lake & Civic", "latitude": 17.4239, "longitude": 78.4738, "grid_x": 7.0, "grid_z": -4.0, "area_sqkm": 6.4, "population": 92000, "elevation_m": 512.0, "drainage_capacity": 0.52, "road_density": 0.78, "green_cover_pct": 38.0, "base_energy_mw": 115.0, "building_height_m": 22.0},
    {"code": "SECN", "name": "Secunderabad", "category": "Rail & Civic Hub", "latitude": 17.4399, "longitude": 78.4983, "grid_x": 14.0, "grid_z": -9.0, "area_sqkm": 14.0, "population": 240000, "elevation_m": 536.0, "drainage_capacity": 0.56, "road_density": 0.86, "green_cover_pct": 19.0, "base_energy_mw": 205.0, "building_height_m": 28.0},
    {"code": "CHAR", "name": "Charminar", "category": "Heritage Core", "latitude": 17.3616, "longitude": 78.4747, "grid_x": 7.0, "grid_z": 16.0, "area_sqkm": 6.9, "population": 265000, "elevation_m": 506.0, "drainage_capacity": 0.41, "road_density": 0.94, "green_cover_pct": 9.0, "base_energy_mw": 158.0, "building_height_m": 18.0},
    {"code": "KUKT", "name": "Kukatpally", "category": "High-Density Residential", "latitude": 17.4849, "longitude": 78.4138, "grid_x": -10.0, "grid_z": -22.0, "area_sqkm": 16.5, "population": 310000, "elevation_m": 544.0, "drainage_capacity": 0.46, "road_density": 0.89, "green_cover_pct": 11.0, "base_energy_mw": 218.0, "building_height_m": 36.0},
    {"code": "LBNR", "name": "LB Nagar", "category": "Transit Gateway", "latitude": 17.3457, "longitude": 78.5522, "grid_x": 25.0, "grid_z": 18.0, "area_sqkm": 13.8, "population": 228000, "elevation_m": 518.0, "drainage_capacity": 0.44, "road_density": 0.85, "green_cover_pct": 13.0, "base_energy_mw": 172.0, "building_height_m": 24.0},
    {"code": "UPPL", "name": "Uppal", "category": "Industrial & Residential", "latitude": 17.4058, "longitude": 78.5591, "grid_x": 26.0, "grid_z": 2.0, "area_sqkm": 14.9, "population": 198000, "elevation_m": 524.0, "drainage_capacity": 0.50, "road_density": 0.80, "green_cover_pct": 16.0, "base_energy_mw": 188.0, "building_height_m": 25.0},
]

HYDERABAD_LOCATIONS: list[dict[str, Any]] = [
    {"zone_code": "HITEC", "name": "Cyber Towers Command Node", "location_type": "landmark", "latitude": 17.4504, "longitude": 78.3808, "capacity": 12000, "description": "Major IT corridor junction & traffic telemetry hub."},
    {"zone_code": "HITEC", "name": "Madhapur Fire Station", "location_type": "fire_station", "latitude": 17.4410, "longitude": 78.3820, "capacity": 6, "description": "Primary rapid fire response station for western IT corridor."},
    {"zone_code": "GACH", "name": "Continental Multi-Specialty Hospital", "location_type": "hospital", "latitude": 17.4178, "longitude": 78.3422, "capacity": 750, "description": "Tertiary trauma and emergency medical center."},
    {"zone_code": "BANJ", "name": "Banjara Hills Traffic Control", "location_type": "police_station", "latitude": 17.4162, "longitude": 78.4428, "capacity": 28, "description": "Central traffic policing and corridor dispatch hub."},
    {"zone_code": "BEGM", "name": "Begumpet Flood Gauge Station", "location_type": "sensor", "latitude": 17.4449, "longitude": 78.4631, "capacity": 1, "description": "Stormwater culvert monitoring sensor node."},
    {"zone_code": "HUSS", "name": "Tank Bund AQI Monitor", "location_type": "sensor", "latitude": 17.4241, "longitude": 78.4748, "capacity": 1, "description": "Simulated lakeside particulate and NO2 monitor."},
    {"zone_code": "SECN", "name": "Gandhi Hospital Emergency", "location_type": "hospital", "latitude": 17.4244, "longitude": 78.5048, "capacity": 1200, "description": "Major public emergency hospital serving central/north Hyderabad."},
    {"zone_code": "SECN", "name": "Secunderabad Fire Depot", "location_type": "fire_station", "latitude": 17.4391, "longitude": 78.5005, "capacity": 8, "description": "Central rail-corridor fire and rescue unit."},
    {"zone_code": "CHAR", "name": "Charminar Heritage Precinct", "location_type": "landmark", "latitude": 17.3616, "longitude": 78.4747, "capacity": 5000, "description": "High-footfall heritage core with narrow drainage lanes."},
    {"zone_code": "CHAR", "name": "Osmania General Hospital", "location_type": "hospital", "latitude": 17.3753, "longitude": 78.4744, "capacity": 950, "description": "South Hyderabad emergency hospital node."},
    {"zone_code": "KUKT", "name": "Kukatpally Fire & Rescue", "location_type": "fire_station", "latitude": 17.4852, "longitude": 78.4105, "capacity": 5, "description": "Northwest residential corridor rescue station."},
    {"zone_code": "LBNR", "name": "LB Nagar Police Command", "location_type": "police_station", "latitude": 17.3471, "longitude": 78.5498, "capacity": 24, "description": "Eastern highway gateway emergency dispatch."},
    {"zone_code": "UPPL", "name": "Uppal Industrial Substation", "location_type": "substation", "latitude": 17.4032, "longitude": 78.5612, "capacity": 320, "description": "East zone 220kV load balancing substation."},
    {"zone_code": "JUBI", "name": "KBR Park Green Reference", "location_type": "sensor", "latitude": 17.4292, "longitude": 78.4184, "capacity": 1, "description": "Green-canopy baseline environmental sensor."},
]


def compute_aqi(pm25: float, pm10: float, no2: float) -> float:
    """Approximate CPCB-inspired composite AQI score from particulates and NO2."""
    sub_pm25 = pm25 * 1.95 if pm25 <= 60 else 117.0 + (pm25 - 60.0) * 1.65
    sub_pm10 = pm10 * 0.92 if pm10 <= 100 else 92.0 + (pm10 - 100.0) * 0.78
    sub_no2 = no2 * 1.15
    return round(float(max(15.0, min(500.0, max(sub_pm25, sub_pm10, sub_no2)))), 1)


def classify_flood_risk(waterlogging_cm: float, drainage_load: float) -> str:
    if waterlogging_cm >= 30.0 or drainage_load >= 1.15:
        return "critical"
    if waterlogging_cm >= 15.0 or drainage_load >= 0.90:
        return "high"
    if waterlogging_cm >= 5.0 or drainage_load >= 0.65:
        return "moderate"
    return "low"


def classify_congestion_risk(index_0_100: float) -> str:
    if index_0_100 >= 80:
        return "critical"
    if index_0_100 >= 62:
        return "high"
    if index_0_100 >= 40:
        return "moderate"
    return "low"


def generate_zone_timeseries(
    zone: dict[str, Any],
    hours: int = 72,
    seed: int = 42,
    end_time: datetime | None = None,
) -> dict[str, list[dict[str, Any]]]:
    """Generate deterministic multi-domain hourly telemetry for one Hyderabad zone."""
    zone_seed = seed + sum(ord(ch) for ch in zone["code"]) * 13
    rng = np.random.default_rng(zone_seed)
    end = end_time or datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)

    traffic_rows: list[dict[str, Any]] = []
    rainfall_rows: list[dict[str, Any]] = []
    pollution_rows: list[dict[str, Any]] = []
    energy_rows: list[dict[str, Any]] = []

    rolling_rain: list[float] = []
    elev_factor = max(0.35, min(1.3, (590.0 - zone["elevation_m"]) / 70.0))
    pop_scale = zone["population"] / 180_000.0
    green_bonus = zone["green_cover_pct"] / 100.0

    for offset in range(hours - 1, -1, -1):
        ts = end - timedelta(hours=offset)
        hour = ts.hour
        is_weekend = ts.weekday() >= 5

        morning_peak = math.exp(-((hour - 9.2) ** 2) / 5.5)
        evening_peak = math.exp(-((hour - 18.8) ** 2) / 6.5)
        peak = (0.72 if is_weekend else 1.0) * (morning_peak + 1.12 * evening_peak)

        rain_wave = max(0.0, math.sin((hours - offset) / 7.0 + zone["grid_x"] * 0.08))
        storm_burst = float(rng.exponential(5.0)) if rng.random() < 0.22 else 0.0
        rainfall_mm = round(max(0.0, (rain_wave * 11.5 + storm_burst) * (0.85 + rng.random() * 0.35)), 2)
        rolling_rain.append(rainfall_mm)
        cum_6h = round(sum(rolling_rain[-6:]), 2)

        drainage_load = round(
            max(0.05, (cum_6h / 58.0) * elev_factor / max(0.28, zone["drainage_capacity"])),
            3,
        )
        waterlogging = round(
            max(0.0, (drainage_load - 0.55) * 42.0 + float(rng.normal(0.0, 1.2))),
            2,
        )
        flood_risk = classify_flood_risk(waterlogging, drainage_load)

        base_vehicles = 950 * zone["road_density"] * (0.7 + 0.45 * pop_scale)
        vehicles = int(
            max(180, base_vehicles * (0.55 + 1.28 * peak) + float(rng.normal(0, 65)))
        )
        rain_slowdown = min(0.45, rainfall_mm * 0.015)
        congestion = round(
            float(
                np.clip(
                    22.0 + 54.0 * peak * zone["road_density"] + rain_slowdown * 42.0 + rng.normal(0, 4.0),
                    8.0,
                    99.0,
                )
            ),
            1,
        )
        avg_speed = round(float(np.clip(58.0 * (1.0 - congestion / 120.0), 7.5, 56.0)), 1)
        incident_flag = bool(congestion > 82.0 or (rainfall_mm > 16.0 and rng.random() < 0.35))

        wind = round(float(np.clip(8.5 + 3.0 * math.sin(hour / 4.0) + rng.normal(0, 1.5), 2.5, 24.0)), 1)
        temp = round(float(np.clip(27.5 + 5.8 * math.sin((hour - 8) / 24.0 * 2 * math.pi) - rainfall_mm * 0.14 + rng.normal(0, 0.7), 19.0, 41.0)), 1)

        emission_pressure = (vehicles / 1400.0) * (1.15 - green_bonus * 0.85)
        pm25 = round(float(np.clip(32.0 + emission_pressure * 48.0 - rainfall_mm * 0.85 - wind * 1.1 + rng.normal(0, 4.5), 14.0, 210.0)), 1)
        pm10 = round(float(np.clip(pm25 * 1.72 + rng.normal(0, 6.0), 26.0, 340.0)), 1)
        no2 = round(float(np.clip(22.0 + emission_pressure * 34.0 - wind * 0.7 + rng.normal(0, 3.0), 8.0, 140.0)), 1)
        co_ppm = round(float(np.clip(0.45 + emission_pressure * 0.95 + rng.normal(0, 0.08), 0.2, 4.5)), 2)
        aqi = compute_aqi(pm25, pm10, no2)

        solar_curve = max(0.0, math.sin((hour - 6.0) / 12.0 * math.pi)) if 6 <= hour <= 18 else 0.0
        demand_curve = 0.74 + 0.32 * math.sin((hour - 7.5) / 24.0 * 2 * math.pi) + 0.12 * evening_peak
        temp_load = max(0.0, (temp - 24.0) * 0.018)
        demand_mw = round(float(max(35.0, zone["base_energy_mw"] * (demand_curve + temp_load) + rng.normal(0, 5.5))), 2)
        peak_capacity = round(zone["base_energy_mw"] * 1.38, 2)
        solar_mw = round(float(max(0.0, peak_capacity * 0.22 * solar_curve * max(0.35, 1.0 - rainfall_mm * 0.025))), 2)
        renewable_ratio = round(min(0.85, (solar_mw + demand_mw * 0.08) / max(1.0, demand_mw)), 3)
        load_factor = round(min(1.15, demand_mw / max(1.0, peak_capacity)), 3)

        traffic_rows.append(
            {
                "recorded_at": ts,
                "vehicle_count": vehicles,
                "avg_speed_kmph": avg_speed,
                "congestion_index": congestion,
                "incident_flag": incident_flag,
                "is_simulated": True,
                "data_source": "SIMULATED",
            }
        )
        rainfall_rows.append(
            {
                "recorded_at": ts,
                "rainfall_mm_hr": rainfall_mm,
                "cumulative_6h_mm": cum_6h,
                "drainage_load_ratio": drainage_load,
                "waterlogging_depth_cm": waterlogging,
                "flood_risk_level": flood_risk,
                "is_simulated": True,
                "data_source": "SIMULATED",
            }
        )
        pollution_rows.append(
            {
                "recorded_at": ts,
                "pm25": pm25,
                "pm10": pm10,
                "no2": no2,
                "co_ppm": co_ppm,
                "aqi": aqi,
                "wind_speed_kmph": wind,
                "temperature_c": temp,
                "is_simulated": True,
                "data_source": "SIMULATED",
            }
        )
        energy_rows.append(
            {
                "recorded_at": ts,
                "demand_mw": demand_mw,
                "peak_capacity_mw": peak_capacity,
                "solar_mw": solar_mw,
                "renewable_ratio": renewable_ratio,
                "load_factor": load_factor,
                "is_simulated": True,
                "data_source": "SIMULATED",
            }
        )

    return {
        "traffic": traffic_rows,
        "rainfall": rainfall_rows,
        "pollution": pollution_rows,
        "energy": energy_rows,
    }
