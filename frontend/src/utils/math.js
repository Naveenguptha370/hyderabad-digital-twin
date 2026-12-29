/** Pure numeric utility helpers for dashboard calculations. */

export function clamp(value, min, max) {
  return Math.max(min, Math.min(max, value));
}

export function roundTo(value, decimals = 2) {
  const factor = 10 ** decimals;
  return Math.round(Number(value || 0) * factor) / factor;
}

export function percentOf(part, total) {
  if (!total || total <= 0) return 0;
  return roundTo((part / total) * 100, 1);
}
