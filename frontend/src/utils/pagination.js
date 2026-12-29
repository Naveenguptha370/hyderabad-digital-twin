/** Safe pagination slicing helper for tabular telemetry views. */

export function paginate(items = [], page = 1, pageSize = 10) {
  const size = Math.max(1, pageSize);
  const totalPages = Math.max(1, Math.ceil(items.length / size));
  const current = Math.max(1, Math.min(totalPages, page));
  const start = (current - 1) * size;
  return {
    page: current,
    pageSize: size,
    totalItems: items.length,
    totalPages,
    items: items.slice(start, start + size),
  };
}
