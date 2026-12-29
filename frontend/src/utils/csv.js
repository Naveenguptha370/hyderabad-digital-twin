/** Pure browser-safe CSV formatting helper for client downloads. */

export function escapeCsvCell(value) {
  const text = String(value ?? '');
  if (/[",\n\r]/.test(text)) {
    return `"${text.replace(/"/g, '""')}"`;
  }
  return text;
}

export function buildCsvDocument(headers, rows) {
  const lines = [headers.map(escapeCsvCell).join(',')];
  rows.forEach((row) => {
    lines.push(row.map(escapeCsvCell).join(','));
  });
  return lines.join('\n');
}
