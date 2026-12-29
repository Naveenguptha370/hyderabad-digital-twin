import { describe, expect, it } from 'vitest';
import { computeAverage, toTopN } from '../utils/chartData';

describe('chartData helpers', () => {
  const rows = [{ v: 10 }, { v: 30 }, { v: 20 }];
  it('returns top N and average cleanly', () => {
    expect(toTopN(rows, 'v', 2)).toEqual([{ v: 30 }, { v: 20 }]);
    expect(computeAverage(rows, 'v')).toBe(20);
    expect(computeAverage([], 'v')).toBe(0);
  });
});
