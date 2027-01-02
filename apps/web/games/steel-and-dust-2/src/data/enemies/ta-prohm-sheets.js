import { sheet } from './enemy-sheet.js';

const BRUTE_STRIPS =
  'idle 2, walk 4, fist 2, swing 4, stride 2, gun 2, ram 2, tank 1, fall 1, hot 1, hurt 1, ko 2';
// one pixel of it is as large as one of the court's own (`density`)
const BRUTE_CELL = { frameWidth: 240, frameHeight: 152, feetX: 128, feetY: 146, density: 0.5 };

export const TA_PROHM_SHEETS = {
  siegeBrute: sheet('siege-brute.png', BRUTE_STRIPS, BRUTE_CELL),
};
