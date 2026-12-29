import { describe, expect, it } from 'vitest';
import { isUrgent, sortBySeverity } from '../utils/severity';

describe('severity utilities', () => {
  it('sorts items by urgency and flags critical/high', () => {
    const sorted = sortBySeverity([{ severity: 'low' }, { severity: 'critical' }, { severity: 'high' }]);
    expect(sorted.map((i) => i.severity)).toEqual(['critical', 'high', 'low']);
    expect(isUrgent('critical')).toBe(true);
    expect(isUrgent('low')).toBe(false);
  });
});
