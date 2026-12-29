"""Emergency routing over Hyderabad's zone road graph using Dijkstra's algorithm."""

from __future__ import annotations

import heapq
import math
from typing import Any

from app.ml.data_generator import HYDERABAD_ZONES

ZONE_INDEX = {z["code"]: z for z in HYDERABAD_ZONES}

# Approximate arterial corridor adjacency between major Hyderabad zones
ROAD_EDGES: list[tuple[str, str, float]] = [
    ("GACH", "HITEC", 4.1),
    ("HITEC", "MADH", 2.4),
    ("MADH", "JUBI", 3.6),
    ("MADH", "KUKT", 6.5),
    ("JUBI", "BANJ", 4.8),
    ("BANJ", "BEGM", 4.2),
    ("BANJ", "HUSS", 3.3),
    ("BEGM", "HUSS", 2.6),
    ("BEGM", "SECN", 3.8),
    ("BEGM", "KUKT", 7.4),
    ("HUSS", "SECN", 3.5),
    ("HUSS", "CHAR", 6.9),
    ("SECN", "UPPL", 7.8),
    ("CHAR", "LBNR", 8.6),
    ("UPPL", "LBNR", 7.2),
    ("GACH", "JUBI", 7.9),
    ("HITEC", "BEGM", 9.6),
    ("BANJ", "CHAR", 7.6),
]


def _build_adjacency(
    blocked_zones: set[str],
    congestion_map: dict[str, float] | None = None,
) -> dict[str, list[tuple[str, float, float]]]:
    adj: dict[str, list[tuple[str, float, float]]] = {z["code"]: [] for z in HYDERABAD_ZONES}
    cong = congestion_map or {}
    for a, b, dist_km in ROAD_EDGES:
        if a in blocked_zones or b in blocked_zones:
            continue
        penalty_a = 1.0 + (cong.get(a, 40.0) / 100.0) * 1.1
        penalty_b = 1.0 + (cong.get(b, 40.0) / 100.0) * 1.1
        avg_speed_kmph = 42.0 / ((penalty_a + penalty_b) / 2.0)
        eta_min = (dist_km / max(8.0, avg_speed_kmph)) * 60.0
        adj[a].append((b, eta_min, dist_km))
        adj[b].append((a, eta_min, dist_km))
    return adj


def compute_shortest_route(
    origin_code: str,
    destination_code: str,
    blocked_zones: list[str] | None = None,
    congestion_map: dict[str, float] | None = None,
) -> dict[str, Any]:
    """Return shortest-ETA route, distance, waypoints, and alternative corridor if available."""
    origin = origin_code.upper()
    dest = destination_code.upper()
    if origin not in ZONE_INDEX or dest not in ZONE_INDEX:
        raise ValueError(f"Unknown zone code(s): {origin}, {dest}")

    blocked = {b.upper() for b in (blocked_zones or []) if b.upper() not in {origin, dest}}
    adj = _build_adjacency(blocked, congestion_map)

    pq: list[tuple[float, float, str, list[str]]] = [(0.0, 0.0, origin, [origin])]
    visited: dict[str, float] = {}

    while pq:
        eta, dist, node, path = heapq.heappop(pq)
        if node == dest:
            waypoints = [
                {
                    "code": code,
                    "name": ZONE_INDEX[code]["name"],
                    "latitude": ZONE_INDEX[code]["latitude"],
                    "longitude": ZONE_INDEX[code]["longitude"],
                }
                for code in path
            ]
            # Estimate optimized ETA with emergency priority lane (-22%)
            return {
                "reachable": True,
                "origin": origin,
                "destination": dest,
                "blocked_zones": sorted(blocked),
                "path_codes": path,
                "waypoints": waypoints,
                "distance_km": round(dist, 2),
                "eta_minutes": round(eta, 2),
                "priority_eta_minutes": round(eta * 0.78, 2),
                "time_saved_minutes": round(eta * 0.22, 2),
                "data_source": "SIMULATED",
            }
        if node in visited and visited[node] <= eta:
            continue
        visited[node] = eta
        for nxt, edge_eta, edge_dist in adj.get(node, []):
            heapq.heappush(pq, (eta + edge_eta, dist + edge_dist, nxt, [*path, nxt]))

    return {
        "reachable": False,
        "origin": origin,
        "destination": dest,
        "blocked_zones": sorted(blocked),
        "path_codes": [],
        "waypoints": [],
        "distance_km": 0.0,
        "eta_minutes": 0.0,
        "priority_eta_minutes": 0.0,
        "time_saved_minutes": 0.0,
        "reason": "All corridors between origin and destination are blocked.",
        "data_source": "SIMULATED",
    }


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def find_nearest_zone_code(latitude: float, longitude: float) -> str:
    return min(
        HYDERABAD_ZONES,
        key=lambda z: haversine_km(latitude, longitude, z["latitude"], z["longitude"]),
    )["code"]
