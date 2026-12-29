import React, { useEffect, useState } from 'react';
import { apiRequest } from '../services/api';
import { DataBadge } from '../components/Common';
import { riskBadgeClass } from '../utils/metrics';

export function AdvisorsView() {
  const [energy, setEnergy] = useState([]);
  const [flood, setFlood] = useState([]);
  const [error, setError] = useState('');

  useEffect(() => {
    Promise.all([apiRequest('/advisors/energy'), apiRequest('/advisors/flood')])
      .then(([e, f]) => {
        setEnergy(e.items || []);
        setFlood(f.items || []);
      })
      .catch((err) => setError(err.message));
  }, []);

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="text-xl font-semibold text-white">Urban Mitigation Advisors</h2>
        <DataBadge source="PREDICTED" />
      </div>

      {error && <div className="control-panel p-3 text-rose-300 text-sm">{error}</div>}

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <div className="control-panel p-4 space-y-2">
          <h3 className="text-sm font-semibold text-emerald-300">Energy Optimization Plan</h3>
          {energy.length === 0 ? (
            <p className="text-xs text-slate-400">No urgent energy actions flagged.</p>
          ) : (
            energy.map((r) => (
              <div key={r.zone_code} className="p-2.5 rounded bg-slate-900/70 border border-borderline text-xs space-y-1">
                <div className="flex justify-between">
                  <span className="text-white font-medium">{r.zone_name}</span>
                  <span className={`px-2 py-0.5 rounded-full border uppercase text-[10px] ${riskBadgeClass(r.priority)}`}>{r.priority}</span>
                </div>
                <p className="text-slate-300">{r.rationale} Target reduction: {r.target_reduction_mw} MW.</p>
              </div>
            ))
          )}
        </div>

        <div className="control-panel p-4 space-y-2">
          <h3 className="text-sm font-semibold text-sky-300">Flood Pump Deployment Plan</h3>
          {flood.slice(0, 6).map((p) => (
            <div key={p.zone_code} className="p-2.5 rounded bg-slate-900/70 border border-borderline text-xs space-y-1">
              <div className="flex justify-between">
                <span className="text-white font-medium">{p.zone_name}</span>
                <span className={`px-2 py-0.5 rounded-full border uppercase text-[10px] ${riskBadgeClass(p.priority)}`}>{p.priority}</span>
              </div>
              <p className="text-slate-300">Score {p.vulnerability_score}/100 · Deploy {p.recommended_pumps} pump(s)</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
