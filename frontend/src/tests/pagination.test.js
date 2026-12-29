import { describe, expect, it } from 'vitest';
import { paginate } from '../utils/pagination';

describe('pagination helpers', () => {
  it('slices pages safely within bounds', () => {
    const res = paginate([1, 2, 3, 4, 5], 2, 2);
    expect(res.items).toEqual([3, 4]);
    expect(res.totalPages).toBe(3);
  });
});
