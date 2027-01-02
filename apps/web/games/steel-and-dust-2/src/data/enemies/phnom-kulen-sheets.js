import { sheet } from './enemy-sheet.js';

const HUNTER_STRIPS =
  'idle 2, walk 2, leap 2, lance 2, aim 2, call 2, lunge 1, kneel 1, asleep 1, ko 1';
// cut into bands `bands` rows high (tools/sheet_bands.py), as his lance and his legs reach far from him
const HUNTER_CELL = { frameWidth: 326, frameHeight: 248, feetX: 196, feetY: 242, bands: 24 };

export const PHNOM_KULEN_SHEETS = {
  prismHunter: sheet('prismHunter.png', HUNTER_STRIPS, HUNTER_CELL),
};
