import { CELL, GRID } from '../config.js';

const WRAP = GRID - 1;

export function createTerrain({ solid, shoreline }) {
  const cellAt = (x, y) => (y & WRAP) * GRID + (x & WRAP);

  return {
    height: (x, deep) => {
      const column = x / CELL;
      const row = deep / CELL;
      const left = Math.floor(column);
      const low = Math.floor(row);
      const alongX = column - left;
      const alongY = row - low;
      const near = solid[cellAt(left, low)] * (1 - alongX) + solid[cellAt(left + 1, low)] * alongX;
      const far =
        solid[cellAt(left, low + 1)] * (1 - alongX) + solid[cellAt(left + 1, low + 1)] * alongX;

      return Math.max(0, near * (1 - alongY) + far * alongY);
    },

    isWater: (x, deep) => shoreline[cellAt(Math.round(x / CELL), Math.round(deep / CELL))] <= 0,
  };
}
