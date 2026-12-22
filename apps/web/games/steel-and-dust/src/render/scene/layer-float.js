import { VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { floodRowAt } from './ambient/water-row.js';

// a layer by the water goes with a zone's flood (`floods`: `by` rows once the flood's line has come
// from the first of `rows` to the second, + down): a boat lifts, reeds go under
export function floodShift({ floods }, game, cameraX) {
  const row = floods ? floodRowAt(game, cameraX + VIEW_WIDTH / 2) : null;
  if (row === null) {
    return 0;
  }

  const [low, high] = floods.rows;

  return Math.round(floods.by * clamp((low - row) / (low - high), 0, 1));
}
