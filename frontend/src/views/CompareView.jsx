import React, { useState } from 'react';
import { BarChart, Bar, CartesianGrid, Legend, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import { apiRequest } from '../services/api';
import { DataBadge } from '../components/Common';

export function CompareView({ zones = [] }) {
  const [selected, setSelected] = useState(['HITEC', 'CHAR', 'JUBI']);
  const [data, setData] = useState(null);
  const [error, setError] = useState('');

  const toggle = (code) => {
    setSelected((prev) => (prev.includes(code) ? prev.filter((c) => c !== code) : [...prev, code]));
  };

  const runCompare = async () => {
    setError('');
    try {
      const res = await apiRequest(`/zones-compare?codes=${encodeURIComponent(selected.join(','))}`);
      setData(res);
    } catch (e) {
      setError(e.message);
    }
  };

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="text-xl font-semibold text-white">Multi-Zone Comparison</h2>
        <DataBadge source="SIMULATED" />
      </div>

      {error && <div className="control-panel p-3 text-rose-300 text-sm">{error}</div>}

      <div className="control-panel p-4 space-y-3">
        <div className="flex flex-wrap gap-2">
          {zones.map((z) => (
            <button
              key={z.code}
              onClick={() => toggle(z.code)}
              className={`px-2.5 py-1 rounded text-xs border transition ${
                selected.includes(z.code)
                  ? 'bg-cyan-500/20 text-cyan-300 border-cyan-500/40'
                  : 'text-slate-400 border-borderline hover:text-white'
              }`}
            >
              {z.name}
            </button>
          ))}
        </div>
        <button
          onClick={runCompare}
          disabled={selected.length === 0}
          className="px-4 py-2 rounded-lg bg-cyan-500 hover:bg-cyan-400 disabled:opacity-50 text-slate-950 font-semibold text-sm"
        >
          Compare Selected Zones ({selected.length})
        </button>
      </div>

      {data && (
        <div className="control-panel p-4 h-80">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={data.zones}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1b2842" />
              <XAxis dataKey="code" stroke="#94a3b8" fontSize={12} />
              <YAxis stroke="#94a3b8" fontSize={12} />
              <Tooltip contentStyle={{ background: '#0c1322', border: '1px solid #1b2842' }} />
              <Legend />
              <Bar dataKey="congestion_index" name="Congestion" fill="#22d3ee" />
              <Bar dataKey="aqi" name="AQI" fill="#f59e0b" />
              <Bar dataKey="waterlogging_depth_cm" name="Waterlog (cm)" fill="#38bdf8" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      )}
    </div>
  );
}
