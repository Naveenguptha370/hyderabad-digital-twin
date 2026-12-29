/** Severity ordering and ranking helpers for alerts and incidents. */

export const SEVERITY_RANK = { critical: 0, high: 1, moderate: 2, medium: 2, low: 3 };

export function sortBySeverity(items = []) {
  return [...items].sort(
    (a, b) => (SEVERITY_RANK[(a.severity || 'low').toLowerCase()] ?? 9) - (SEVERITY_RANK[(b.severity || 'low').toLowerCase()] ?? 9)
  );
}

export function isUrgent(level) {
  return ['critical', 'high'].includes((level || '').toLowerCase());
}
