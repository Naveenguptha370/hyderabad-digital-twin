import { describe, expect, it } from 'vitest';
import { safeReadJson, safeWriteJson } from '../utils/storage';

describe('storage helpers', () => {
  it('reads and writes JSON safely with fallback', () => {
    const map = new Map();
    const fake = { getItem: (k) => map.get(k) ?? null, setItem: (k, v) => map.set(k, v) };
    expect(safeWriteJson(fake, 'layer', { active: 'flood' })).toBe(true);
    expect(safeReadJson(fake, 'layer')).toEqual({ active: 'flood' });
    expect(safeReadJson(fake, 'missing', { active: 'traffic' })).toEqual({ active: 'traffic' });
  });
});
