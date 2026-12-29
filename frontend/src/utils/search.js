/** Case-insensitive multi-field filtering helper for zone lists. */

export function filterByQuery(items = [], query = '', fields = ['name', 'code']) {
  const q = query.trim().toLowerCase();
  if (!q) return items;
  return items.filter((item) =>
    fields.some((f) => String(item[f] ?? '').toLowerCase().includes(q))
  );
}
