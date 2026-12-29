/** Safe download filename helper for exported reports. */

export function sanitizeFilename(name, extension = 'csv') {
  const base = String(name || 'report')
    .toLowerCase()
    .replace(/[^a-z0-9_-]+/g, '_')
    .replace(/^_+|_+$/g, '');
  const ext = String(extension || 'csv').replace(/[^a-z0-9]/gi, '').toLowerCase();
  return `${base || 'report'}.${ext || 'csv'}`;
}
