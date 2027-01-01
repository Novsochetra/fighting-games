import { sheet } from './enemy-sheet.js';

const TYRANT_STRIPS = 'idle 2, walk 4, shot 2, rake 4, leap 4, signal 3, rest 2, hurt 1, ko 2';
const TYRANT_CELL = { frameWidth: 336, frameHeight: 268, feetX: 174, feetY: 262 };

export const BANTEAY_SREI_DAWN_SHEETS = {
  tyrant: sheet('tyrant.png', TYRANT_STRIPS, TYRANT_CELL),
};
