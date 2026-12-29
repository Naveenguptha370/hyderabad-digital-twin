import React, { useEffect, useState } from 'react';
import { Database } from 'lucide-react';
import { apiRequest } from '../services/api';

export function DbDiagnosticsView() {
  const [report, setReport] = useState(null);
  const [error, setError] = useState('');

  useEffect(() => {
    apiRequest('/admin/db-diagnostics').then(setReport).catch((e) => setError(e.message));
  }, []);

  return (
    <div className="space-y-4">
      <h2 className="text-xl font-semibold text-white flex items-center gap-2">
        <Database className="w-5 h-5 text-cyan-400" /> SQLite Database Diagnostics
      </h2>
      {error && <div className="control-panel p-3 text-amber-300 text-sm">{error} (Sign in as admin or analyst.)</div>}
      {report && (
        <>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
            <div className="control-panel p-3"><p className="text-[10px] uppercase text-slate-400">Engine</p><p className="font-mono text-white uppercase">{report.engine}</p></div>
            <div className="control-panel p-3"><p className="text-[10px] uppercase text-slate-400">Journal Mode</p><p className="font-mono text-emerald-300 uppercase">{report.journal_mode}</p></div>
            <div className="control-panel p-3"><p className="text-[10px] uppercase text-slate-400">Integrity</p><p className="font-mono text-emerald-300 uppercase">{report.integrity_check}</p></div>
            <div className="control-panel p-3"><p className="text-[10px] uppercase text-slate-400">Tables</p><p className="font-mono text-cyan-300">{report.table_count}</p></div>
          </div>
          <div className="control-panel p-4 grid grid-cols-2 md:grid-cols-4 gap-2 text-xs">
            {Object.entries(report.row_counts || {}).map(([tbl, count]) => (
              <div key={tbl} className="p-2 rounded bg-slate-900/70 border border-borderline flex justify-between">
                <span className="text-slate-300 truncate">{tbl}</span>
                <span className="font-mono text-cyan-300">{count}</span>
              </div>
            ))}
          </div>
        </>
      )}
    </div>
  );
}
