import { describe, expect, it } from 'vitest';
import { buildCsvDocument, escapeCsvCell } from '../utils/csv';

describe('csv export utilities', () => {
  it('escapes commas and quotes per RFC-4180', () => {
    expect(escapeCsvCell('HITEC, "West"')).toBe('"HITEC, ""West"""');
    expect(escapeCsvCell(42)).toBe('42');
  });

  it('builds multi-line CSV documents', () => {
    const csv = buildCsvDocument(['code', 'name'], [['CHAR', 'Charminar']]);
    expect(csv).toBe('code,name\nCHAR,Charminar');
  });
});
