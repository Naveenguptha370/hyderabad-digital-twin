import { describe, expect, it } from 'vitest';
import { formatShortDate, formatShortTime } from '../utils/dates';

describe('date formatting helpers', () => {
  it('formats ISO timestamps safely', () => {
    expect(formatShortTime('2026-12-29T06:45:00Z')).toBe('06:45 UTC');
    expect(formatShortDate('2026-12-29T06:45:00Z')).toBe('2026-12-29');
    expect(formatShortTime('invalid')).toBe('—');
  });
});
