import { WALL_LEFT } from './23-preah-khan-wall-left.js';
import { WALL_RIGHT } from './23-preah-khan-wall-right.js';

// `[offset, name, where, lift]`: a lift counts from the ground under the piece. From the scaffold to the breach everything
// is ChatGPT's own stone and wood, cut and laid by `pk_wall_painted.py`, which prints these lines
const PAINTED = [
  [315, 'painted-great', 'behind', -11],
  // its pulley is over 588
  [597, 'painted-hoist', 'behind', 48],
  [517, 'painted-stump', 80],
  [611, 'painted-rampart', -21],
  [660, 'painted-lamp', 19],
  [587, 'painted-heap', -30],
  [818, 'painted-breach', -63],
  [346, 'painted-stair', -46],
  [490, 'painted-ground', -40],
];

// first drawn first: each end has pieces under the painted middle and pieces over it
export const WALL_DRESS = [
  ...WALL_LEFT.under,
  ...WALL_RIGHT.under,
  ...PAINTED,
  ...WALL_LEFT.over,
  ...WALL_RIGHT.over,
];
