import React, { useState } from 'react';
import { Download } from 'lucide-react';

export function ExportCsvButton({ domain = 'traffic' }) {
  const [busy, setBusy] = useState(false);

  const handleExport = async () => {
    setBusy(true);
    try {
      const res = await fetch(`/api/v1/exports/${domain}.csv`);
      if (!res.ok) throw new Error(`Export failed (${res.status})`);
      const blob = await res.blob();
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `hyderabad_${domain}.csv`;
      a.click();
      URL.revokeObjectURL(url);
    } finally {
      setBusy(false);
    }
  };

  return (
    <button
      onClick={handleExport}
      disabled={busy}
      className="px-3 py-1.5 rounded-lg border border-borderline bg-panel hover:border-cyan-500/40 text-xs text-slate-200 flex items-center gap-1.5 disabled:opacity-50"
    >
      <Download className="w-3.5 h-3.5 text-cyan-400" />
      {busy ? 'Exporting...' : `Export ${domain.toUpperCase()} CSV`}
    </button>
  );
}
