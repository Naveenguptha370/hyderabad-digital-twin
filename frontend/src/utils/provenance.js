/** Strict data provenance labeling helpers for UI badges and tooltips. */

export const PROVENANCE_LABELS = {
  REAL: 'Live verified municipal sensor feed',
  SIMULATED: 'Deterministic synthetic dataset for demo/testing',
  PREDICTED: 'Scikit-learn model forecast with uncertainty bounds',
  SIMULATED_TRAINING_SET: 'Model trained on labeled synthetic history',
};

export function describeProvenance(source) {
  return PROVENANCE_LABELS[source] || PROVENANCE_LABELS.SIMULATED;
}

export function isSimulatedOrPredicted(source) {
  return source !== 'REAL';
}
