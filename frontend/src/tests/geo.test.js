import { describe, expect, it } from 'vitest';
import { haversineDistanceKm, isValidCoord } from '../utils/geo';

describe('geo helpers', () => {
  it('computes Hyderabad distances and validates coordinates', () => {
    const dist = haversineDistanceKm(17.4435, 78.3772, 17.3616, 78.4747);
    expect(dist).toBeGreaterThan(10);
    expect(dist).toBeLessThan(18);
    expect(isValidCoord(17.4, 78.4)).toBe(true);
    expect(isValidCoord(200, 78.4)).toBe(false);
  });
});
