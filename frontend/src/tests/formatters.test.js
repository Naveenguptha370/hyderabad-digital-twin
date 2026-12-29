import { describe, expect, it } from 'vitest';
import { formatCompactNumber, formatMw, formatPct } from '../utils/formatters';

describe('formatter helpers', () => {
  it('formats MW, percentages, and compact counts', () => {
    expect(formatMw(215.44)).toBe('215.4 MW');
    expect(formatPct(0.684)).toBe('68%');
    expect(formatCompactNumber(240000)).toBe('240.0k');
  });
});
