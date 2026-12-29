/** Formatting helpers for Dijkstra emergency route summaries. */

export function formatRoutePath(codes = []) {
  return codes.length > 0 ? codes.join(' -> ') : 'Unreachable';
}

export function formatTimeSaved(etaMin, priorityEtaMin) {
  const saved = Math.max(0, Number(etaMin || 0) - Number(priorityEtaMin || 0));
  return `${saved.toFixed(1)} min saved`;
}
