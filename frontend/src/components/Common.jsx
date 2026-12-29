import React from 'react';

const BADGE_MAP = {
  REAL: 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40',
  SIMULATED: 'bg-cyan-500/20 text-cyan-300 border-cyan-500/40',
  PREDICTED: 'bg-violet-500/20 text-violet-300 border-violet-500/40',
  SIMULATED_TRAINING_SET: 'bg-amber-500/20 text-amber-300 border-amber-500/40',
};

export function DataBadge({ source = 'SIMULATED', className = '' }) {
  const style = BADGE_MAP[source] || BADGE_MAP.SIMULATED;
  return (
    <span
      className={`inline-flex items-center px-2 py-0.5 text-[10px] font-mono uppercase tracking-wider rounded-full border ${style} ${className}`}
    >
      {source}
    </span>
  );
}

export function KpiCard({ label, value, unit = '', sublabel, source = 'SIMULATED', icon: Icon, accent = 'text-cyan-400' }) {
  return (
    <div className="control-panel p-4 flex flex-col gap-2 hover:border-cyan-500/40 transition-colors">
      <div className="flex items-center justify-between gap-2">
        <span className="text-xs uppercase tracking-wider text-slate-400 font-medium">{label}</span>
        {Icon && <Icon className={`w-4 h-4 ${accent}`} />}
      </div>
      <div className="flex items-baseline gap-1.5">
        <span className="text-2xl font-semibold text-white font-mono">{value}</span>
        {unit && <span className="text-xs text-slate-400">{unit}</span>}
      </div>
      <div className="flex items-center justify-between gap-2 mt-auto">
        <span className="text-xs text-slate-400 truncate">{sublabel}</span>
        <DataBadge source={source} />
      </div>
    </div>
  );
}
