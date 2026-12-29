/** Pure helpers for preparing numeric Recharts data arrays. */

export function toTopN(items = [], valueKey, n = 6) {
  return [...items]
    .sort((a, b) => Number(b[valueKey] || 0) - Number(a[valueKey] || 0))
    .slice(0, n);
}

export function computeAverage(items = [], valueKey) {
  if (items.length === 0) return 0;
  const sum = items.reduce((acc, item) => acc + Number(item[valueKey] || 0), 0);
  return Number((sum / items.length).toFixed(2));
}
