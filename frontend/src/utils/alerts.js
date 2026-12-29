/** Pure alert filtering and severity counting helpers for frontend views. */

export function filterAlerts(alerts = [], { severity = 'all', domain = 'all', query = '' } = {}) {
  const q = query.trim().toLowerCase();
  return alerts.filter((a) => {
    if (severity !== 'all' && a.severity !== severity) return false;
    if (domain !== 'all' && a.domain !== domain) return false;
    if (q && !`${a.zone_name} ${a.message} ${a.domain}`.toLowerCase().includes(q)) return false;
    return true;
  });
}

export function countBySeverity(alerts = []) {
  return alerts.reduce(
    (acc, a) => {
      const key = (a.severity || 'low').toLowerCase();
      acc[key] = (acc[key] || 0) + 1;
      return acc;
    },
    { critical: 0, high: 0, moderate: 0, low: 0 }
  );
}
