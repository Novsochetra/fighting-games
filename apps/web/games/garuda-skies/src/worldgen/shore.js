import { CELL, GRID } from '../config.js';
import { WRAP } from './rows.js';

const FARTHEST = 900;
const LEAD_ROWS = FARTHEST / CELL;

function sweepRow(distance, y, step) {
  const row = (y & WRAP) * GRID;
  const last = ((y - step) & WRAP) * GRID;
  const slanted = CELL * Math.SQRT2;
  let beside = distance[row + (step > 0 ? WRAP : 0)];

  for (let i = 0; i < GRID; i++) {
    const x = step > 0 ? i : WRAP - i;
    const left = distance[last + ((x - 1) & WRAP)] + slanted;
    const right = distance[last + ((x + 1) & WRAP)] + slanted;
    const above = distance[last + x] + CELL;
    beside = Math.min(distance[row + x], left, right, above, beside + CELL);
    distance[row + x] = beside;
  }
}

// Two-pass chamfer distance. It starts as many rows early as a coast is seen from, so the far edge
// reaches across the seam.
function spreadDistance(distance) {
  for (let y = -LEAD_ROWS; y < GRID; y++) {
    sweepRow(distance, y, 1);
  }

  for (let y = GRID + LEAD_ROWS; y >= 0; y--) {
    sweepRow(distance, y, -1);
  }
}

function markCoast({ distance, ground }, index, beside) {
  const height = ground[index];
  const other = ground[beside];
  if (height > 0 === other > 0) {
    return;
  }

  const share = Math.abs(height) / (Math.abs(height) + Math.abs(other));
  distance[index] = Math.min(distance[index], share * CELL);
  distance[beside] = Math.min(distance[beside], (1 - share) * CELL);
}

export function shoreDistance(ground) {
  const distance = new Float32Array(GRID * GRID).fill(FARTHEST);

  for (let y = 0; y < GRID; y++) {
    const below = ((y + 1) & WRAP) * GRID;
    for (let x = 0; x < GRID; x++) {
      const index = y * GRID + x;
      markCoast({ distance, ground }, index, y * GRID + ((x + 1) & WRAP));
      markCoast({ distance, ground }, index, below + x);
    }
  }

  spreadDistance(distance);
  for (let index = 0; index < distance.length; index++) {
    distance[index] = ground[index] > 0 ? distance[index] : -distance[index];
  }

  return distance;
}

export function shore({ recipe, ground }) {
  const shoreline = shoreDistance(ground);

  for (let index = 0; index < ground.length; index++) {
    const spot = {
      distance: shoreline[index],
      height: ground[index],
      mapX: (index % GRID) / GRID,
      mapY: Math.floor(index / GRID) / GRID,
    };
    ground[index] = spot.distance > 0 ? recipe.coast(spot) : recipe.seabed(spot);
  }

  return { ground, shoreline };
}
