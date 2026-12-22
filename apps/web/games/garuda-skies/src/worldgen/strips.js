import { GRID } from '../config.js';
import { wrap } from '../lib/scalar.js';

export function stripsOf(size, count) {
  const edge = (i) => Math.round((size * i) / count);

  return Array.from({ length: count }, (_, i) => ({ from: edge(i), upto: edge(i + 1) }));
}

export function sliceRows(rows, { from, upto }, margin) {
  const part = new rows.constructor((upto - from + margin * 2) * GRID);

  for (let y = from - margin; y < upto + margin; y++) {
    const start = wrap(y, GRID) * GRID;
    part.set(rows.subarray(start, start + GRID), (y - from + margin) * GRID);
  }

  return part;
}

export const sliceAll = (sheets, strip, margin) =>
  Object.fromEntries(
    Object.entries(sheets).map(([name, rows]) => [name, sliceRows(rows, strip, margin)]),
  );

function joinSheets(parts) {
  const total = parts.reduce((sum, part) => sum + part.length, 0);
  const joined = new parts[0].constructor(total);
  let start = 0;

  for (const part of parts) {
    joined.set(part, start);
    start += part.length;
  }

  return joined;
}

export async function runStrips(pool, name, size, inputFor) {
  const parts = await Promise.all(
    stripsOf(size, pool.size).map((strip) => pool.run(name, { ...strip, ...inputFor(strip) })),
  );
  const names = Object.keys(parts[0]);

  return Object.fromEntries(names.map((key) => [key, joinSheets(parts.map((part) => part[key]))]));
}
