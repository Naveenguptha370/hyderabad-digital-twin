import React, { useEffect, useState } from 'react';
import { api } from '../services/api';
import { DataBadge } from '../components/Common';

export function ModelsView() {
  const [status, setStatus] = useState(null);
  const [history, setHistory] = useState([]);
  const [error, setError] = useState('');

  useEffect(() => {
    Promise.all([api.modelsStatus(), api.simulationHistory()])
      .then(([m, h]) => {
        setStatus(m);
        setHistory(h.items || []);
      })
      .catch((e) => setError(e.message));
  }, []);

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="text-xl font-semibold text-white">ML Model Performance & History</h2>
        <DataBadge source="SIMULATED_TRAINING_SET" />
      </div>

      {error && <div className="control-panel p-3 text-rose-300 text-sm">{error}</div>}

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {status &&
          Object.entries(status.models).map(([key, model]) => (
            <div key={key} className="control-panel p-4 space-y-2">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-semibold uppercase text-cyan-300">{key} Model</h3>
                <DataBadge source="PREDICTED" />
              </div>
              <p className="text-xs font-mono text-slate-400">{model.name}</p>
              <div className="grid grid-cols-2 gap-2 pt-1">
                {Object.entries(model.metrics || {}).map(([mk, mv]) => (
                  <div key={mk} className="p-2 rounded bg-slate-900/70 border border-borderline">
                    <p className="text-[10px] uppercase text-slate-400">{mk}</p>
                    <p className="text-sm font-mono text-white">{mv}</p>
                  </div>
                ))}
              </div>
            </div>
          ))}
      </div>

      <div className="control-panel p-4">
        <h3 className="text-sm font-semibold text-white mb-3">Saved Simulation Scenarios (SQLite)</h3>
        {history.length === 0 ? (
          <p className="text-sm text-slate-400">No saved scenarios yet. Run one in the Simulation Lab.</p>
        ) : (
          <div className="space-y-2">
            {history.map((item) => (
              <div key={item.id} className="p-3 rounded-lg bg-slate-900/70 border border-borderline flex flex-wrap items-center justify-between gap-2 text-xs">
                <div>
                  <p className="text-white font-semibold">{item.name}</p>
                  <p className="text-slate-400">
                    Rain {item.parameters.rainfall_multiplier}x · Vehicles {item.parameters.vehicle_multiplier}x · Energy {item.parameters.energy_multiplier}x
                  </p>
                </div>
                <div className="flex items-center gap-2">
                  <span className="font-mono text-cyan-300">Risk {item.overall_risk_score ?? '—'}/100</span>
                  <DataBadge source="PREDICTED" />
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
