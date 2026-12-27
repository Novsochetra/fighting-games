import { sheet } from './enemy-sheet.js';

// Krut's wings reach high and wide, and his sheet is drawn at two pixels to a world pixel at the scale
// of 1.5 the bosses' blows are measured at
const WING_BOSS = { frameWidth: 364, frameHeight: 296, feetX: 178, feetY: 292, density: 1.5 };

export const PREAH_KHAN_SHEETS = {
  krut: sheet(
    'krut.png',
    'idle 8, walk 8, attack 6/3, hurt 3, ko 5, windup 3, gale 4, swoop 4, rise 3, stoop 3, land 4, perch 4, bow 3, ascend 4',
    WING_BOSS,
  ),
};
