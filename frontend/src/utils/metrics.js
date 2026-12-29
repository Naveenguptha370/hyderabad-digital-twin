/** Pure utility helpers for formatting, risk styling, and 3D color mapping. */

export function riskColorHex(level) {
  switch ((level || '').toLowerCase()) {
    case 'critical':
      return '#f43f5e';
    case 'high':
      return '#f59e0b';
    case 'moderate':
      return '#38bdf8';
    default:
      return '#10b981';
  }
}

export function riskBadgeClass(level) {
  switch ((level || '').toLowerCase()) {
    case 'critical':
      return 'bg-rose-500/20 text-rose-300 border-rose-500/40';
    case 'high':
      return 'bg-amber-500/20 text-amber-300 border-amber-500/40';
    case 'moderate':
      return 'bg-sky-500/20 text-sky-300 border-sky-500/40';
    default:
      return 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40';
  }
}

export function zoneMetricValue(zone, layer) {
  if (!zone) return 0;
  if (layer === 'flood') return zone.flood?.waterlogging_depth_cm ?? 0;
  if (layer === 'pollution') return zone.pollution?.aqi ?? 0;
  if (layer === 'energy') return zone.energy?.demand_mw ?? 0;
  return zone.traffic?.congestion_index ?? 0;
}

export function zoneLayerColor(zone, layer) {
  const val = zoneMetricValue(zone, layer);
  if (layer === 'flood') {
    if (val >= 28) return 0xf43f5e;
    if (val >= 14) return 0xf59e0b;
    if (val >= 5) return 0x38bdf8;
    return 0x10b981;
  }
  if (layer === 'pollution') {
    if (val >= 220) return 0xf43f5e;
    if (val >= 150) return 0xf59e0b;
    if (val >= 95) return 0x38bdf8;
    return 0x10b981;
  }
  if (layer === 'energy') {
    const lf = zone.energy?.load_factor ?? 0;
    if (lf >= 0.92) return 0xf43f5e;
    if (lf >= 0.78) return 0xf59e0b;
    if (lf >= 0.62) return 0x38bdf8;
    return 0x10b981;
  }
  if (val >= 80) return 0xf43f5e;
  if (val >= 62) return 0xf59e0b;
  if (val >= 40) return 0x38bdf8;
  return 0x10b981;
}

export function formatDelta(pct) {
  const n = Number(pct || 0);
  const sign = n > 0 ? '+' : '';
  return `${sign}${n.toFixed(1)}%`;
}

export function computeOverallStatus(summary) {
  if (!summary) return 'unknown';
  if (summary.high_flood_zones >= 4 || summary.avg_aqi >= 200 || summary.avg_congestion >= 80) {
    return 'critical';
  }
  if (summary.high_flood_zones >= 2 || summary.avg_aqi >= 140 || summary.avg_congestion >= 62) {
    return 'high';
  }
  if (summary.avg_aqi >= 95 || summary.avg_congestion >= 45) {
    return 'moderate';
  }
  return 'low';
}
