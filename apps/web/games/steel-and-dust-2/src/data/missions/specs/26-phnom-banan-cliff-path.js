const RISE = 80;
const PLACE = 64;
const OWN_WIDTH = undefined;
const LOOK = 'cliff';

// the plank walk round the rock, on the road before the Shrine Cave: two runs of planks pinned to the
// cliff, a ledge of stone between them, the second a step lower. They come down behind whoever walks
// them, and a fall puts him out on the cave's side, as the way back is gone
export const CLIFF_PATH = {
  gullies: [
    [-256, -128, 'air', 'onward'],
    [-112, 16, 'air', 'onward'],
  ],
  fallingPlanks: [
    [-256 + PLACE / 2, RISE, OWN_WIDTH, LOOK],
    [-256 + PLACE * 1.5, RISE, OWN_WIDTH, LOOK],
    [-112 + PLACE / 2, RISE - 8, OWN_WIDTH, LOOK],
    [-112 + PLACE * 1.5, RISE - 8, OWN_WIDTH, LOOK],
  ],
};
