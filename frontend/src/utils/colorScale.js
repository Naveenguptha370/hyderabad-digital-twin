/** Linear color ramp helper for normalized 0-1 heatmap overlays. */

export function normalizeRatio(value, min, max) {
  if (max <= min) return 0;
  return Math.max(0, Math.min(1, (value - min) / (max - min)));
}

export function ratioToRiskHex(ratio) {
  const r = Math.max(0, Math.min(1, ratio));
  if (r >= 0.75) return '#f43f5e';
  if (r >= 0.5) return '#f59e0b';
  if (r >= 0.25) return '#38bdf8';
  return '#10b981';
}
