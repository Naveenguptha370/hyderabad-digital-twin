import React, { useEffect, useRef } from 'react';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';
import { riskColorHex, zoneMetricValue } from '../utils/metrics';

/** OpenStreetMap 2D GIS overlay powered by Leaflet (free, no paid keys). */
export function CityMapOSM({ zones = [], activeLayer = 'traffic', routeWaypoints = [], onSelectZone }) {
  const mapEl = useRef(null);
  const mapRef = useRef(null);
  const layerGroupRef = useRef(null);

  useEffect(() => {
    if (!mapEl.current || mapRef.current) return;
    const map = L.map(mapEl.current).setView([17.4126, 78.4482], 11);
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: '&copy; OpenStreetMap contributors',
      maxZoom: 18,
    }).addTo(map);
    mapRef.current = map;
    layerGroupRef.current = L.layerGroup().addTo(map);

    return () => {
      map.remove();
      mapRef.current = null;
    };
  }, []);

  useEffect(() => {
    const group = layerGroupRef.current;
    if (!group) return;
    group.clearLayers();

    zones.forEach((zone) => {
      const value = zoneMetricValue(zone, activeLayer);
      const level =
        activeLayer === 'flood'
          ? zone.flood?.flood_risk_level
          : value >= 80
            ? 'critical'
            : value >= 62
              ? 'high'
              : 'moderate';
      const color = riskColorHex(level);
      const marker = L.circleMarker([zone.latitude, zone.longitude], {
        radius: 10,
        color,
        fillColor: color,
        fillOpacity: 0.55,
        weight: 2,
      });
      marker.bindPopup(
        `<strong>${zone.name}</strong><br/>Layer: ${activeLayer}<br/>Value: ${value}<br/>Source: SIMULATED`
      );
      marker.on('click', () => onSelectZone?.(zone.code));
      marker.addTo(group);
    });

    if (routeWaypoints.length >= 2) {
      const coords = routeWaypoints.map((w) => [w.latitude, w.longitude]);
      L.polyline(coords, { color: '#22d3ee', weight: 4, dashArray: '8,6' }).addTo(group);
    }
  }, [zones, activeLayer, routeWaypoints, onSelectZone]);

  return (
    <div
      ref={mapEl}
      className="w-full h-[430px] rounded-xl border border-borderline overflow-hidden"
      aria-label="OpenStreetMap Hyderabad GIS view"
    />
  );
}
