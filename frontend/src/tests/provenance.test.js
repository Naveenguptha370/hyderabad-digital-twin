import { describe, expect, it } from 'vitest';
import { describeProvenance, isSimulatedOrPredicted } from '../utils/provenance';

describe('provenance helpers', () => {
  it('explains data source labels accurately', () => {
    expect(describeProvenance('PREDICTED')).toMatch(/Scikit-learn/i);
    expect(isSimulatedOrPredicted('SIMULATED')).toBe(true);
    expect(isSimulatedOrPredicted('REAL')).toBe(false);
  });
});
