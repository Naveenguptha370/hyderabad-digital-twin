import { describe, expect, it } from 'vitest';
import { formatRoutePath, formatTimeSaved } from '../utils/routing';

describe('routing display helpers', () => {
  it('formats route paths and time saved', () => {
    expect(formatRoutePath(['GACH', 'HITEC', 'SECN'])).toBe('GACH -> HITEC -> SECN');
    expect(formatRoutePath([])).toBe('Unreachable');
    expect(formatTimeSaved(18.5, 14.0)).toBe('4.5 min saved');
  });
});
