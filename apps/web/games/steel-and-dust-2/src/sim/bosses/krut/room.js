import { screenEdges } from '../../fighters/arena-bounds.js';
import { clearOfStorm } from '../storm-front.js';

// so far past the screen's edge he is out of sight, and up in this row, his wings raised or not
export const OUTSIDE = 96;
export const OUT_OF_SIGHT = -24;

// half of him with his wings folded, and a little air between him and the dust
const HALF = 44;

// how far he flies: up to `by` from the screen's edges, and never into his own dust, or he would strike
// from where nobody sees him
export function roomToFly(game, by) {
  const { left, right } = screenEdges(game);
  const clear = clearOfStorm(game);

  return {
    min: clear.left > left ? Math.max(left + by, clear.left + HALF) : left + by,
    max: clear.right < right ? Math.min(right - by, clear.right - HALF) : right - by,
  };
}
