import { describe, expect, it } from 'vitest';
import { sanitizeFilename } from '../utils/download';

describe('download filename sanitizer', () => {
  it('produces safe lowercase filenames', () => {
    expect(sanitizeFilename('Hyderabad Traffic / 2026!', 'csv')).toBe('hyderabad_traffic_2026.csv');
    expect(sanitizeFilename('   ', 'json')).toBe('report.json');
  });
});
