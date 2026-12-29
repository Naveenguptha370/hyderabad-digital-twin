"""Grounded AI City Assistant with strict REAL vs SIMULATED vs PREDICTED labeling."""

from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Any

from sqlalchemy.orm import Session

from app.services.simulation import run_simulation
from app.services.snapshot import get_city_snapshot


def answer_city_question(db: Session, question: str) -> dict[str, Any]:
    q = question.lower().strip()
    snapshot = get_city_snapshot(db)
    zones = snapshot["zones"]
    sources = ["SIMULATED"]
    highlights: list[dict[str, Any]] = []
    followups = [
        "What happens if rainfall increases by 40%?",
        "Which neighborhoods have the highest pollution?",
        "How can emergency response improve?",
    ]

    # Scenario percentage check (e.g. "rainfall increases by 40%")
    pct_match = re.search(r"(\d+)\s*%", q)
    if ("rain" in q or "flood" in q) and pct_match:
        pct = min(400, max(5, int(pct_match.group(1))))
        mult = 1.0 + pct / 100.0
        sim = run_simulation(
            db,
            name=f"Assistant +{pct}% Rainfall Check",
            rainfall_multiplier=mult,
            save=False,
        )
        sources = ["SIMULATED", "PREDICTED"]
        top_risk = sim["zone_impacts"][:3]
        highlights = [
            {
                "zone": z["name"],
                "metric": f"{z['predicted_waterlogging_cm']} cm waterlogging",
                "risk": z["risk_grade"],
                "data_source": "PREDICTED",
            }
            for z in top_risk
        ]
        answer = (
            f"Under a +{pct}% rainfall scenario (multiplier {mult:.2f}x), city-wide average "
            f"waterlogging is **PREDICTED** to move from {sim['baseline']['avg_waterlogging_cm']} cm "
            f"to {sim['predicted']['avg_waterlogging_cm']} cm ({sim['deltas']['waterlogging_pct']:+.1f}%). "
            f"Highest projected risk zones: {', '.join(z['name'] for z in top_risk)}. "
            f"Overall risk score is {sim['overall_risk_score']}/100 ({sim['risk_grade']})."
        )
    elif "traffic" in q or "congest" in q:
        ranked = sorted(zones, key=lambda z: z["traffic"]["congestion_index"], reverse=True)[:4]
        highlights = [
            {
                "zone": z["name"],
                "metric": f"{z['traffic']['congestion_index']}/100 congestion ({z['traffic']['avg_speed_kmph']} km/h)",
                "risk": "high" if z["traffic"]["congestion_index"] >= 62 else "moderate",
                "data_source": "SIMULATED",
            }
            for z in ranked
        ]
        answer = (
            "Based on the latest **SIMULATED** telemetry in SQLite, the most congested areas are "
            + ", ".join(f"{z['name']} ({z['traffic']['congestion_index']}/100)" for z in ranked)
            + ". Consider staggering IT corridor shifts or routing emergency traffic via lower-density bypass corridors."
        )
    elif "flood" in q or "water" in q or "rain" in q:
        ranked = sorted(zones, key=lambda z: z["flood"]["waterlogging_depth_cm"], reverse=True)[:4]
        highlights = [
            {
                "zone": z["name"],
                "metric": f"{z['flood']['waterlogging_depth_cm']} cm (drainage {z['flood']['drainage_load_ratio']})",
                "risk": z["flood"]["flood_risk_level"],
                "data_source": "SIMULATED",
            }
            for z in ranked
        ]
        answer = (
            "Based on **SIMULATED** rainfall and drainage records, the highest flood-risk neighborhoods are "
            + ", ".join(
                f"{z['name']} ({z['flood']['waterlogging_depth_cm']} cm, {z['flood']['flood_risk_level']})"
                for z in ranked
            )
            + ". Lower-elevation zones with lower drainage capacity (such as Charminar, Begumpet, and LB Nagar) require priority stormwater clearance."
        )
    elif "pollut" in q or "aqi" in q or "pm2" in q or "air" in q:
        ranked = sorted(zones, key=lambda z: z["pollution"]["aqi"], reverse=True)[:4]
        highlights = [
            {
                "zone": z["name"],
                "metric": f"AQI {z['pollution']['aqi']} (PM2.5 {z['pollution']['pm25']})",
                "risk": "high" if z["pollution"]["aqi"] >= 150 else "moderate",
                "data_source": "SIMULATED",
            }
            for z in ranked
        ]
        answer = (
            "According to the latest **SIMULATED** air-quality records, the highest pollution zones are "
            + ", ".join(f"{z['name']} (AQI {z['pollution']['aqi']})" for z in ranked)
            + ". Zones with denser green cover such as Jubilee Hills and Hussain Sagar generally maintain lower particulate concentrations."
        )
    elif "energy" in q or "power" in q or "electric" in q:
        ranked = sorted(zones, key=lambda z: z["energy"]["demand_mw"], reverse=True)[:4]
        highlights = [
            {
                "zone": z["name"],
                "metric": f"{z['energy']['demand_mw']} MW (load {round(z['energy']['load_factor']*100)}%)",
                "risk": "high" if z["energy"]["load_factor"] >= 0.82 else "moderate",
                "data_source": "SIMULATED",
            }
            for z in ranked
        ]
        answer = (
            f"City-wide **SIMULATED** electricity demand totals {snapshot['summary']['total_energy_mw']} MW "
            f"(solar contribution: {snapshot['summary']['total_solar_mw']} MW). Top consuming zones are "
            + ", ".join(f"{z['name']} ({z['energy']['demand_mw']} MW)" for z in ranked)
            + "."
        )
    elif "emergency" in q or "response" in q or "route" in q or "hospital" in q:
        ranked = sorted(zones, key=lambda z: z["traffic"]["congestion_index"], reverse=True)[:3]
        highlights = [
            {
                "zone": z["name"],
                "metric": f"Congestion {z['traffic']['congestion_index']} / Flood {z['flood']['flood_risk_level']}",
                "risk": z["flood"]["flood_risk_level"],
                "data_source": "SIMULATED",
            }
            for z in ranked
        ]
        answer = (
            "Using our **SIMULATED** road graph and emergency routing engine (Dijkstra shortest-ETA), "
            "priority signal preemption can cut estimated response times by roughly 22%. "
            f"Currently, congestion hotspots that may slow dispatch are {', '.join(z['name'] for z in ranked)}. "
            "Use the Emergency Response module to test blocked-zone detours."
        )
    else:
        s = snapshot["summary"]
        answer = (
            f"Hyderabad Digital Twin summary (**SIMULATED** baseline): avg congestion {s['avg_congestion']}/100, "
            f"avg AQI {s['avg_aqi']}, avg rainfall {s['avg_rainfall_mm_hr']} mm/hr, "
            f"total energy demand {s['total_energy_mw']} MW, and {s['high_flood_zones']} zone(s) at elevated flood risk. "
            "Ask about traffic, flooding, pollution, energy, emergency response, or a percentage rainfall scenario."
        )

    return {
        "question": question,
        "answer": answer,
        "data_sources": sources,
        "provenance_note": "No live municipal sensors are connected in this environment. Telemetry is SIMULATED; scenario forecasts are PREDICTED by Scikit-learn models.",
        "highlights": highlights,
        "suggested_followups": followups,
        "timestamp": datetime.now(timezone.utc),
    }
