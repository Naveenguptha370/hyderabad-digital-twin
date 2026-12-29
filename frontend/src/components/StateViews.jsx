import React from 'react';
import { AlertCircle, Inbox, Loader2 } from 'lucide-react';

export function LoadingState({ message = 'Loading telemetry...' }) {
  return (
    <div className="control-panel p-8 flex items-center justify-center gap-2 text-slate-300 text-sm">
      <Loader2 className="w-4 h-4 animate-spin text-cyan-400" />
      <span>{message}</span>
    </div>
  );
}

export function ErrorState({ message = 'Unable to load data.', onRetry }) {
  return (
    <div className="control-panel p-6 border-rose-500/40 text-center space-y-2">
      <AlertCircle className="w-5 h-5 text-rose-400 mx-auto" />
      <p className="text-sm text-rose-200">{message}</p>
      {onRetry && (
        <button onClick={onRetry} className="px-3 py-1 rounded bg-rose-500/20 border border-rose-500/40 text-xs text-rose-200">
          Retry
        </button>
      )}
    </div>
  );
}

export function EmptyState({ message = 'No records available.' }) {
  return (
    <div className="control-panel p-8 text-center text-slate-400 text-sm space-y-2">
      <Inbox className="w-5 h-5 mx-auto opacity-70" />
      <p>{message}</p>
    </div>
  );
}
