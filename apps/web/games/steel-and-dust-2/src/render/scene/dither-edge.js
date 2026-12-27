import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';

// an ordered dither, so two pictures trade pixels across a soft edge in an even, steady pattern
const BAYER = [
  [0, 8, 2, 10],
  [12, 4, 14, 6],
  [3, 11, 1, 9],
  [15, 7, 13, 5],
];
const CELL = 4;

export const thresholdAt = (column, row) => (BAYER[row % 4][column % 4] + 0.5) / 16;

export function ditherCells({ line, width, keep, cell = CELL }) {
  const start = Math.round(line - width / 2);
  const cells = [];
  for (let x = Math.max(0, start); x < Math.min(VIEW_WIDTH, start + width); x += cell) {
    const share = (x + cell / 2 - start) / width;
    for (let y = 0; y < VIEW_HEIGHT; y += cell) {
      const after = thresholdAt(x / cell, y / cell) < share;
      if (after === (keep === 'after')) {
        cells.push([x, y, cell]);
      }
    }
  }

  return cells;
}
