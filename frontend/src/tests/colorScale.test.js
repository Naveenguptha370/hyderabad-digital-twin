import { describe, expect, it } from 'vitest';
import { normalizeRatio, ratioToRiskHex } from '../utils/colorScale';

describe('colorScale helpers', () => {
  it('normalizes ratios and maps risk hex colors', () => {
    expect(normalizeRatio(50, 0, 100)).toBe(0.5);
    expect(ratioToRiskHex(0.9)).toBe('#f43f5e');
    expect(ratioToRiskHex(0.1)).toBe('#10b981');
  });
});
