import { describe, expect, it } from 'vitest';
import { filterByQuery } from '../utils/search';

describe('search helpers', () => {
  const items = [{ code: 'HITEC', name: 'HITEC City' }, { code: 'CHAR', name: 'Charminar' }];
  it('filters case-insensitively across fields', () => {
    expect(filterByQuery(items, 'hitec')).toHaveLength(1);
    expect(filterByQuery(items, 'char')[0].code).toBe('CHAR');
    expect(filterByQuery(items, '')).toHaveLength(2);
  });
});
