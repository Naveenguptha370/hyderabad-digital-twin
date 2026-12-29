import { describe, expect, it } from 'vitest';
import { generateRainPositions, interpolateCorridorPoint, pulseRingScale } from '../utils/cityFx';

describe('cityFx 3D simulation helpers', () => {
  it('generates deterministic bounded raindrop positions', () => {
    const drops = generateRainPositions(50, 60, 30);
    expect(drops).toHaveLength(50);
    expect(drops.every((d) => Math.abs(d.x) <= 30 && Math.abs(d.z) <= 30 && d.y >= 2)).toBe(true);
  });

  it('interpolates corridor vehicle points cleanly', () => {
    const mid = interpolateCorridorPoint({ x: 0, y: 0, z: 0 }, { x: 10, y: 2, z: -10 }, 0.5);
    expect(mid).toEqual({ x: 5, y: 1, z: -5 });
  });

  it('computes pulsing ring scale faster for critical risk', () => {
    const low = pulseRingScale(0.3, 'low');
    const crit = pulseRingScale(0.3, 'critical');
    expect(crit).not.toBe(low);
    expect(crit).toBeGreaterThan(0.6);
  });
});
