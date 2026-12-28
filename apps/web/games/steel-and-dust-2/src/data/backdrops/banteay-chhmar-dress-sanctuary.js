import { playing, still } from './banteay-chhmar-dress-make.js';

// the sanctuary's (`sa-`); cut by concepts/stages/banteay-chhmar/scripts/bc_ec_dress.py. The terrace's own
// front and its ruined end lie over the road's tiles, from the walk line to the foot of the screen
// (bc_sun_terrace.py)
export const SANCTUARY_PIECES = {
  ...still('sa-terrace sa-terrace-east sa-ruin', { sink: 66 }),
  // along the walk to it (bc_sun_stones.py)
  ...still('sa-crown'),
  ...playing('sa-fire-bowl', 4, 7, { lit: [[23, 8]] }),
};
