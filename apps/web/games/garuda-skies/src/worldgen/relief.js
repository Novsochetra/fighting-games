import { COARSE_GRID, GRID } from '../config.js';
import { coarseIndex } from './rows.js';

function cubicWeights(ratio) {
  const square = ratio * ratio;
  const cube = square * ratio;

  return [
    (1 - 3 * ratio + 3 * square - cube) / 6,
    (4 - 6 * square + 3 * cube) / 6,
    (1 + 3 * ratio + 3 * square - 3 * cube) / 6,
    cube / 6,
  ];
}

function smoothColumns(land, y) {
  const columns = new Float32Array(COARSE_GRID);
  const place = (y * COARSE_GRID) / GRID;
  const sourceY = Math.floor(place);
  const weights = cubicWeights(place - sourceY);

  for (let x = 0; x < COARSE_GRID; x++) {
    for (let i = 0; i < 4; i++) {
      columns[x] += land[coarseIndex(x, sourceY + i - 1)] * weights[i];
    }
  }

  return columns;
}

function smoothRow(land, y) {
  const row = new Float32Array(GRID);
  const columns = smoothColumns(land, y);

  for (let x = 0; x < GRID; x++) {
    const place = (x * COARSE_GRID) / GRID;
    const sourceX = Math.floor(place);
    const weights = cubicWeights(place - sourceX);
    for (let i = 0; i < 4; i++) {
      row[x] += columns[(sourceX + i - 1) & (COARSE_GRID - 1)] * weights[i];
    }
  }

  return row;
}

export function relief({ recipe, land, from, upto }) {
  const ground = new Float32Array((upto - from) * GRID);

  for (let y = from; y < upto; y++) {
    const row = smoothRow(land, y);
    for (let x = 0; x < GRID; x++) {
      const spot = { mapX: x / GRID, mapY: y / GRID, height: row[x] };
      ground[(y - from) * GRID + x] = recipe.detail(spot);
    }
  }

  return { ground };
}
