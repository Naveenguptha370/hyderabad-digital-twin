import React, { useEffect, useState } from 'react';
import { apiRequest } from '../services/api';
import { DataBadge } from '../components/Common';
import { countBySeverity, filterAlerts } from '../utils/alerts';
import { riskBadgeClass } from '../utils/metrics';

export function AlertsView() {
  const [alerts, setAlerts] = useState([]);
  const [severity, setSeverity] = useState('all');
  const [domain, setDomain] = useState('all');
  const [query, setQuery] = useState('');
  const [error, setError] = useState('');

  useEffect(() => {
    apiRequest('/alerts')
      .then((res) => setAlerts(res.items || []))
      .catch((e) => setError(e.message));
  }, []);

  const filtered = filterAlerts(alerts, { severity, domain, query });
  const counts = countBySeverity(alerts);

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="text-xl font-semibold text-white">Active Threshold Alerts</h2>
        <DataBadge source="SIMULATED" />
      </div>

      {error && <div className="control-panel p-3 text-rose-300 text-sm">{error}</div>}

      <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
        {['critical', 'high', 'moderate', 'low'].map((lvl) => (
          <div key={lvl} className="control-panel p-3 flex items-center justify-between">
            <span className="text-xs uppercase text-slate-400">{lvl}</span>
            <span className="text-lg font-mono text-white">{counts[lvl] || 0}</span>
          </div>
        ))}
      </div>

      <div className="control-panel p-3 flex flex-wrap gap-2">
        <input
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Search zone or message..."
          className="flex-1 min-w-[200px] bg-slate-900 border border-borderline rounded-lg px-3 py-1.5 text-sm text-white"
        />
        <select value={severity} onChange={(e) => setSeverity(e.target.value)} className="bg-slate-900 border border-borderline rounded-lg px-3 py-1.5 text-sm text-white">
          <option value="all">All Severities</option>
          <option value="critical">Critical</option>
          <option value="high">High</option>
        </select>
        <select value={domain} onChange={(e) => setDomain(e.target.value)} className="bg-slate-900 border border-borderline rounded-lg px-3 py-1.5 text-sm text-white">
          <option value="all">All Domains</option>
          <option value="traffic">Traffic</option>
          <option value="flood">Flood</option>
          <option value="pollution">Pollution</option>
          <option value="energy">Energy</option>
        </select>
      </div>

      <div className="space-y-2">
        {filtered.length === 0 ? (
          <div className="control-panel p-6 text-center text-sm text-slate-400">No matching alerts.</div>
        ) : (
          filtered.map((item, idx) => (
            <div key={`${item.zone_code}-${item.domain}-${idx}`} className="control-panel p-3 flex flex-wrap items-center justify-between gap-2">
              <div>
                <p className="text-sm text-white font-medium">{item.message}</p>
                <p className="text-xs text-slate-400 uppercase">{item.zone_name} · {item.domain}</p>
              </div>
              <span className={`px-2 py-0.5 text-[10px] rounded-full border uppercase ${riskBadgeClass(item.severity)}`}>
                {item.severity}
              </span>
            </div>
          ))
        )}
      </div>
    </div>
  );
}
