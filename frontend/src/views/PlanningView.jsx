import React, { useEffect, useState } from 'react';
import { apiRequest } from '../services/api';
import { DataBadge } from '../components/Common';

export function PlanningView() {
  const [uhi, setUhi] = useState([]);
  const [green, setGreen] = useState([]);
  const [ev, setEv] = useState([]);
  const [error, setError] = useState('');

  useEffect(() => {
    Promise.all([
      apiRequest('/planning/uhi'),
      apiRequest('/planning/green-corridors'),
      apiRequest('/planning/ev-charging'),
    ])
      .then(([u, g, e]) => {
        setUhi(u.items || []);
        setGreen(g.items || []);
        setEv(e.items || []);
      })
      .catch((err) => setError(err.message));
  }, []);

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="text-xl font-semibold text-white">Urban Planning & Sustainability</h2>
        <DataBadge source="PREDICTED" />
      </div>
      {error && <div className="control-panel p-3 text-rose-300 text-sm">{error}</div>}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <div className="control-panel p-4 space-y-2">
          <h3 className="text-sm font-semibold text-amber-300">Heat Island Top Zones</h3>
          {uhi.slice(0, 5).map((z) => (
            <div key={z.code} className="p-2 rounded bg-slate-900/70 border border-borderline text-xs flex justify-between">
              <span className="text-white">{z.name}</span>
              <span className="font-mono text-amber-300">{z.uhi_score}/100 ({z.tier})</span>
            </div>
          ))}
        </div>
        <div className="control-panel p-4 space-y-2">
          <h3 className="text-sm font-semibold text-emerald-300">Green Corridor Priority</h3>
          {green.slice(0, 5).map((z) => (
            <div key={z.code} className="p-2 rounded bg-slate-900/70 border border-borderline text-xs flex justify-between">
              <span className="text-white">{z.name}</span>
              <span className="font-mono text-emerald-300">+{z.estimated_trees_needed} trees</span>
            </div>
          ))}
        </div>
        <div className="control-panel p-4 space-y-2">
          <h3 className="text-sm font-semibold text-cyan-300">EV Fast Charger Needs</h3>
          {ev.slice(0, 5).map((z) => (
            <div key={z.code} className="p-2 rounded bg-slate-900/70 border border-borderline text-xs flex justify-between">
              <span className="text-white">{z.name}</span>
              <span className="font-mono text-cyan-300">{z.recommended_fast_chargers} chargers</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
