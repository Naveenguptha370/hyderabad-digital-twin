import { describe, expect, it } from 'vitest';
import { countBySeverity, filterAlerts } from '../utils/alerts';

describe('alert utilities', () => {
  const sample = [
    { zone_name: 'Charminar', domain: 'flood', severity: 'critical', message: 'Waterlogging 32cm' },
    { zone_name: 'HITEC City', domain: 'traffic', severity: 'high', message: 'Heavy congestion' },
    { zone_name: 'Uppal', domain: 'energy', severity: 'moderate', message: 'Load rising' },
  ];

  it('filters by severity, domain, and search query', () => {
    expect(filterAlerts(sample, { severity: 'critical' })).toHaveLength(1);
    expect(filterAlerts(sample, { domain: 'traffic' })).toHaveLength(1);
    expect(filterAlerts(sample, { query: 'charminar' })).toHaveLength(1);
  });

  it('counts alerts by severity', () => {
    expect(countBySeverity(sample)).toEqual({ critical: 1, high: 1, moderate: 1, low: 0 });
  });
});
