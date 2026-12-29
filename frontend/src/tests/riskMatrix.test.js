import { describe, expect, it } from 'vitest';
import { filterByGrade, sortByCompositeRisk } from '../utils/riskMatrix';

describe('riskMatrix frontend utils', () => {
  const rows = [
    { code: 'A', composite_risk: 42, grade: 'moderate' },
    { code: 'B', composite_risk: 81, grade: 'critical' },
  ];

  it('sorts and filters risk matrix rows', () => {
    expect(sortByCompositeRisk(rows)[0].code).toBe('B');
    expect(filterByGrade(rows, 'critical')).toHaveLength(1);
  });
});
