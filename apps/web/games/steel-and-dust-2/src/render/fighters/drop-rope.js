import { ROPE_COLORS } from '../../art/rope-colors.js';
import { PIXEL, snap } from '../fx/fine-pixels.js';

// the rope's end in his hand stands this far over his feet on the highest of his rope frames
// (vineman.png `rope`), whose own rope runs on from there to his hand
export const ROPE_END_UP = 27;
const SCREEN_TOP = -8;

// a raider dropping in on a rope hangs from it all the way down out of the trees: the rope is
// three sheet pixels wide, a pale strand down the middle, a dark edge either side, on the
// screen pixels his frame draws its own rope on
export function drawDropRope(painter, fighter) {
  const left = snap(fighter.x) - (fighter.facing > 0 ? 2 * PIXEL : PIXEL);
  const bottom = snap(fighter.y) - ROPE_END_UP;
  const height = bottom - SCREEN_TOP;
  painter.use(ROPE_COLORS.edge).rect(left, SCREEN_TOP, 3 * PIXEL, height);
  painter.use(ROPE_COLORS.strand).rect(left + PIXEL, SCREEN_TOP, PIXEL, height);
}
