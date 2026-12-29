/** Pure helpers for sorting and filtering composite zone risk rows. */

export function sortByCompositeRisk(rows = [], descending = true) {
  return [...rows].sort((a, b) =>
    descending ? b.composite_risk - a.composite_risk : a.composite_risk - b.composite_risk
  );
}

export function filterByGrade(rows = [], grade = 'all') {
  if (grade === 'all') return rows;
  return rows.filter((r) => (r.grade || '').toLowerCase() === grade.toLowerCase());
}
