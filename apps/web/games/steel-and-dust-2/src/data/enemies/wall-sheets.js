import { sheet } from './enemy-sheet.js';

const REACHING = { frameWidth: 160, frameHeight: 96, feetX: 72, feetY: 92 };

// `wall` is the carving and the place it leaves, `seam` the light that runs round it, `wake` its way
// out of the stone; `stride` is how far the walk goes in one round, so their heavy feet never slide
export const WALL_SHEETS = {
  stonespear: {
    ...sheet(
      'stone-spear.png',
      'idle 4, walk 8, attack 10/5, hurt 4, ko 9, sweep 10/4, block 3, kneel 4, wall 2, seam 8, wake 7',
      REACHING,
    ),
    stride: 28,
    pace: { idle: 14 },
  },
  stoneshield: {
    ...sheet(
      'stone-shield.png',
      'idle 4, walk 8, attack 10/5, hurt 4, ko 9, shove 8/3, block 3, kneel 4, wall 2, seam 8, wake 7',
      REACHING,
    ),
    stride: 20,
    pace: { idle: 16 },
  },
  stonedrum: {
    ...sheet(
      'stone-drum.png',
      'idle 4, walk 8, attack 8/3, hurt 4, ko 9, kneel 4, wall 2, seam 8, wake 7',
      REACHING,
    ),
    stride: 16,
    pace: { idle: 14 },
  },
};
