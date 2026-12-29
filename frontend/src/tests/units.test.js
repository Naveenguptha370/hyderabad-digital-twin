import { describe, expect, it } from 'vitest';
import { celsiusToFahrenheit, kmphToMs, mmToInches } from '../utils/units';

describe('unit conversion helpers', () => {
  it('converts speed, temperature, and rainfall accurately', () => {
    expect(kmphToMs(36)).toBe(10);
    expect(celsiusToFahrenheit(25)).toBe(77);
    expect(mmToInches(25.4)).toBe(1);
  });
});
