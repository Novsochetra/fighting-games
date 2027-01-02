import { sheet } from './enemy-sheet.js';

// at the game's own pixels, one of the sheet to one of the world (`density`); the soles on one line, his round window
// over the middle (concepts/stages/tonle-sap-2/scripts/ts_king_sheet.py)
const KING_CELL = { frameWidth: 240, frameHeight: 168, feetX: 120, feetY: 162, density: 0.5 };
const KING_STRIPS =
  'idle 2, walk 2, harpoon 2, claw 2, drill 3, bombs 1, pressure 1, hurt 1, ko 2, asleep 1';

export const PRESSURE_KING_SHEETS = {
  pressureKing: sheet('pressureKing.png', KING_STRIPS, KING_CELL),
};
