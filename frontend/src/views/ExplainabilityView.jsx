import React, { useEffect, useState } from 'react';
import { BarChart, Bar, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import { apiRequest } from '../services/api';
import { DataBadge } from '../components/Common';

export function ExplainabilityView() {
  const [data, setData] = useState(null);
  const [domain, setDomain] = useState('traffic');
  const [error, setError] = useState('');

  useEffect(() => {
    apiRequest('/models/explain').then(setData).catch((e) => setError(e.message));
  }, []);

  const rows = data?.[domain] || [];

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="text-xl font-semibold text-white">Explainable AI — Feature Importance</h2>
        <DataBadge source="SIMULATED_TRAINING_SET" />
      </div>

      {error && <div className="control-panel p-3 text-rose-300 text-sm">{error}</div>}

      <div className="flex gap-2">
        {['traffic', 'flood', 'pollution', 'energy'].map((d) => (
          <button
            key={d}
            onClick={() => setDomain(d)}
            className={`px-3 py-1 rounded text-xs uppercase border ${
              domain === d
                ? 'bg-violet-500/20 text-violet-300 border-violet-500/40'
                : 'text-slate-400 border-borderline'
            }`}
          >
            {d}
          </button>
        ))}
      </div>

      <div className="control-panel p-4 h-80">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={rows} layout="vertical" margin={{ left: 40 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#1b2842" />
            <XAxis type="number" stroke="#94a3b8" fontSize={11} />
            <YAxis dataKey="feature" type="category" stroke="#94a3b8" fontSize={11} width={110} />
            <Tooltip contentStyle={{ background: '#0c1322', border: '1px solid #1b2842' }} />
            <Bar dataKey="importance" fill="#a78bfa" radius={[0, 6, 6, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
