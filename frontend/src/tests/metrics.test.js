import { describe, expect, it } from 'vitest';
import {
  computeOverallStatus,
  formatDelta,
  riskColorHex,
  zoneLayerColor,
  zoneMetricValue,
} from '../utils/metrics';

describe('metrics utilities', () => {
  it('formats deltas with sign', () => {
    expect(formatDelta(12.34)).toBe('+12.3%');
    expect(formatDelta(-4.5)).toBe('-4.5%');
    expect(formatDelta(0)).toBe('0.0%');
  });

  it('maps risk levels to hex colors', () => {
    expect(riskColorHex('critical')).toBe('#f43f5e');
    expect(riskColorHex('high')).toBe('#f59e0b');
    expect(riskColorHex('low')).toBe('#10b981');
  });

  it('computes zone metrics and overall city status', () => {
    const zone = {
      traffic: { congestion_index: 84 },
      flood: { waterlogging_depth_cm: 18 },
      pollution: { aqi: 165 },
      energy: { demand_mw: 210, load_factor: 0.85 },
    };
    expect(zoneMetricValue(zone, 'traffic')).toBe(84);
    expect(zoneMetricValue(zone, 'flood')).toBe(18);
    expect(zoneLayerColor(zone, 'traffic')).toBe(0xf43f5e);
    expect(computeOverallStatus({ high_flood_zones: 5, avg_aqi: 100, avg_congestion: 50 })).toBe('critical');
    expect(computeOverallStatus({ high_flood_zones: 0, avg_aqi: 70, avg_congestion: 30 })).toBe('low');
  });
});
