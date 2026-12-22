import { groundAt, waterAt } from '../../sim/stage/terrain.js';
import { CELL } from './block-sheet.js';

const inside = (mass, x, y) => x >= mass.from && x < mass.to && y >= mass.top && y < mass.bottom;

// what is solid, cell by cell, judged at each cell's middle: the ground under the height table (a
// gap open to the air or to water has none) and every block standing free of it
export function solidGrid(terrain, masses) {
  const tops = new Map();
  const groundTop = (column) => {
    if (!tops.has(column)) {
      const x = column * CELL + CELL / 2;
      tops.set(column, waterAt(terrain, x) ? Infinity : groundAt(terrain, x));
    }

    return tops.get(column);
  };

  return (column, row) => {
    const y = row * CELL + CELL / 2;
    if (y >= groundTop(column)) {
      return true;
    }

    const x = column * CELL + CELL / 2;

    return masses.some((mass) => inside(mass, x, y));
  };
}

// how many solid cells stand over each solid one, unbroken, down a column (the depth a course
// darkens by)
export function depthsDown(solid, { column, rows }) {
  const depths = [];
  let run = 0;
  for (let row = 0; row < rows; row++) {
    run = solid(column, row) ? run + 1 : 0;
    depths.push(run - 1);
  }

  return depths;
}

export function openSides(solid, { column, row }) {
  return {
    top: !solid(column, row - 1),
    bottom: !solid(column, row + 1),
    left: !solid(column - 1, row),
    right: !solid(column + 1, row),
  };
}
