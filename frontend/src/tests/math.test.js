import { describe, expect, it } from 'vitest';
import { clamp, percentOf, roundTo } from '../utils/math';

describe('math utilities', () => {
  it('clamps, rounds, and computes percentages safely', () => {
    expect(clamp(150, 0, 100)).toBe(100);
    expect(roundTo(3.14159, 2)).toBe(3.14);
    expect(percentOf(25, 200)).toBe(12.5);
    expect(percentOf(10, 0)).toBe(0);
  });
});
