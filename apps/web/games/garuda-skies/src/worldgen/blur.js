import { GRID } from '../config.js';
import { WRAP } from './rows.js';

function blurRows(source, radius) {
  const result = new Float32Array(source.length);
  const share = 1 / (radius * 2 + 1);

  for (let start = 0; start < source.length; start += GRID) {
    let sum = 0;
    for (let i = -radius; i <= radius; i++) {
      sum += source[start + (i & WRAP)];
    }

    for (let x = 0; x < GRID; x++) {
      result[start + x] = sum * share;
      sum += source[start + ((x + radius + 1) & WRAP)] - source[start + ((x - radius) & WRAP)];
    }
  }

  return result;
}

// Walks row by row with one running sum per column: walking down columns would miss the cache each
// step.
function blurColumns(source, radius) {
  const result = new Float32Array(source.length);
  const share = 1 / (radius * 2 + 1);
  const sums = new Float64Array(GRID);

  for (let i = -radius; i <= radius; i++) {
    const row = (i & WRAP) * GRID;
    for (let x = 0; x < GRID; x++) {
      sums[x] += source[row + x];
    }
  }

  for (let y = 0; y < GRID; y++) {
    const joining = ((y + radius + 1) & WRAP) * GRID;
    const leaving = ((y - radius) & WRAP) * GRID;
    for (let x = 0; x < GRID; x++) {
      result[y * GRID + x] = sums[x] * share;
      sums[x] += source[joining + x] - source[leaving + x];
    }
  }

  return result;
}

export const blur = (source, radius) => blurColumns(blurRows(source, radius), radius);
