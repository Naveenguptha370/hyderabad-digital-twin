import React, { useEffect, useState } from 'react';
import { api } from '../services/api';
import { DataBadge } from '../components/Common';
import { CityMapOSM } from '../components/CityMapOSM';
import { riskBadgeClass } from '../utils/metrics';

export function EmergencyView({ zones = [] }) {
  const [incidents, setIncidents] = useState([]);
  const [origin, setOrigin] = useState('SECN');
  const [destination, setDestination] = useState('HITEC');
  const [blocked, setBlocked] = useState('BEGM');
  const [route, setRoute] = useState(null);
  const [error, setError] = useState('');

  useEffect(() => {
    api.incidents().then((d) => setIncidents(d.incidents || [])).catch((e) => setError(e.message));
  }, []);

  const handleRoute = async () => {
    setError('');
    try {
      const blockedList = blocked
        .split(',')
        .map((s) => s.trim().toUpperCase())
        .filter(Boolean);
      const res = await api.calculateRoute({
        origin_zone: origin,
        destination_zone: destination,
        blocked_zones: blockedList,
      });
      setRoute(res);
    } catch (e) {
      setError(e.message);
    }
  };

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="text-xl font-semibold text-white">Emergency Response Simulator</h2>
        <DataBadge source="SIMULATED" />
      </div>

      {error && <div className="control-panel p-3 text-rose-300 border-rose-500/40 text-sm">{error}</div>}

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <div className="control-panel p-4 space-y-3">
          <h3 className="text-sm font-semibold text-cyan-300">Dijkstra Priority Routing</h3>
          <label className="block text-xs text-slate-400">
            Origin Zone
            <select
              className="mt-1 w-full bg-slate-900 border border-borderline rounded-lg px-3 py-2 text-sm text-white"
              value={origin}
              onChange={(e) => setOrigin(e.target.value)}
            >
              {zones.map((z) => (
                <option key={z.code} value={z.code}>{z.name} ({z.code})</option>
              ))}
            </select>
          </label>
          <label className="block text-xs text-slate-400">
            Destination Zone
            <select
              className="mt-1 w-full bg-slate-900 border border-borderline rounded-lg px-3 py-2 text-sm text-white"
              value={destination}
              onChange={(e) => setDestination(e.target.value)}
            >
              {zones.map((z) => (
                <option key={z.code} value={z.code}>{z.name} ({z.code})</option>
              ))}
            </select>
          </label>
          <label className="block text-xs text-slate-400">
            Blocked Zones (comma-separated codes)
            <input
              className="mt-1 w-full bg-slate-900 border border-borderline rounded-lg px-3 py-2 text-sm text-white"
              value={blocked}
              onChange={(e) => setBlocked(e.target.value)}
              placeholder="BEGM, HUSS"
            />
          </label>
          <button
            onClick={handleRoute}
            className="w-full py-2 rounded-lg bg-cyan-500 hover:bg-cyan-400 text-slate-950 font-semibold text-sm transition"
          >
            Calculate Fastest Route
          </button>

          {route && (
            <div className="p-3 rounded-lg bg-slate-900/70 border border-borderline text-xs space-y-1">
              <p className="text-white font-semibold">
                {route.reachable ? `Path: ${route.path_codes.join(' → ')}` : route.reason}
              </p>
              {route.reachable && (
                <>
                  <p className="text-slate-300">Distance: <span className="font-mono text-cyan-300">{route.distance_km} km</span></p>
                  <p className="text-slate-300">Standard ETA: <span className="font-mono">{route.eta_minutes} min</span></p>
                  <p className="text-emerald-300">Priority ETA: <span className="font-mono">{route.priority_eta_minutes} min</span> (saves {route.time_saved_minutes} min)</p>
                </>
              )}
            </div>
          )}
        </div>

        <div className="lg:col-span-2 control-panel p-3">
          <CityMapOSM
            zones={zones}
            activeLayer="traffic"
            routeWaypoints={route?.waypoints || []}
          />
        </div>
      </div>

      <div className="control-panel p-4">
        <h3 className="text-sm font-semibold text-white mb-3">Active Simulated Incidents</h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
          {incidents.map((inc) => (
            <div key={inc.id} className="p-3 rounded-lg bg-slate-900/70 border border-borderline space-y-1.5">
              <div className="flex items-center justify-between gap-2">
                <span className="text-xs font-mono text-cyan-300 uppercase">{inc.incident_type}</span>
                <span className={`px-2 py-0.5 text-[10px] rounded-full border uppercase ${riskBadgeClass(inc.severity)}`}>
                  {inc.severity}
                </span>
              </div>
              <p className="text-sm text-white font-medium">{inc.title}</p>
              <p className="text-xs text-slate-400">Unit: {inc.assigned_unit} · ETA {inc.eta_minutes} min</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
