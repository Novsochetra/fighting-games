import { COARSE_GRID } from '../config.js';

export function outline({ recipe, from, upto }) {
  const land = new Float32Array((upto - from) * COARSE_GRID);

  for (let y = from; y < upto; y++) {
    for (let x = 0; x < COARSE_GRID; x++) {
      land[(y - from) * COARSE_GRID + x] = recipe.outline(x / COARSE_GRID, y / COARSE_GRID);
    }
  }

  return { land };
}
