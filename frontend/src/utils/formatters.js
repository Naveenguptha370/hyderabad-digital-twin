/** Formatting helpers for numeric telemetry and units across dashboards. */

export function formatMw(value) {
  return `${Number(value || 0).toFixed(1)} MW`;
}

export function formatPct(ratio) {
  return `${Math.round(Number(ratio || 0) * 100)}%`;
}

export function formatCompactNumber(value) {
  const n = Number(value || 0);
  if (n >= 1_000_000) return `${(n / 1_000_000).toFixed(2)}M`;
  if (n >= 1_000) return `${(n / 1_000).toFixed(1)}k`;
  return String(Math.round(n));
}
