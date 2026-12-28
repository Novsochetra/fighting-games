import { playing, still } from './banteay-chhmar-dress-make.js';

const SUNK = still('bc-sunk-blocks bc-sunk-plinth bc-sunk-stack');

const GROWN = playing(
  'bc-weed-a bc-weed-b bc-weed-c bc-stems-low bc-stems-mid bc-stems-deep',
  4,
  16,
);

export const WATER_PIECES = { ...SUNK, ...GROWN, ...playing('bc-bubbles', 8, 7) };
