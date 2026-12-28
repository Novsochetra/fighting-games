import { playing, still } from './banteay-chhmar-dress-make.js';

// the Heart's (`he-`); cut by concepts/stages/banteay-chhmar/scripts/bc_ec_dress.py
export const HEART_PIECES = {
  ...still(`
    he-pillar he-pillar-low he-pillar-stump hide-roots hide-lintel he-fern he-fern-dark
    he-mushrooms he-curtain-thin-48 he-lintel he-fern-bed he-lotus he-face he-spring he-root-nest`),
  ...still('he-doorway-propped he-niche-1 he-niche-2 he-niche-3', { behind: true }),
  ...playing('he-candles-b', 4, 7, {
    lit: [
      [3, 2],
      [9, 7],
    ],
  }),
  ...playing('he-candles', 4, 7, {
    lit: [
      [3, 5],
      [9, 10],
    ],
  }),
};
