import { playing, still } from './banteay-chhmar-dress-make.js';

export const MOAT_PIECES = {
  // the quay's front over the road's tiles, down to the foot of the screen
  // (concepts/stages/banteay-chhmar/scripts/bc_sun_terrace.py)
  ...still('mt-quay', { sink: 74 }),
  // the air tables swim it (bc_dress_morning.py cuts it)
  ...playing('mt-duck', 2, 30, { sink: 2 }),
};
