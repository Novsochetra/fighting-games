import { sheet } from './enemy-sheet.js';
import { QUARRY_SHEETS } from './quarry-sheets.js';
import { HIVE_TITAN_STRIPS } from './hive-titan-sheet.js';
import { WALL_SHEETS } from './wall-sheets.js';

const HIVE_TITAN_ROWS = Object.entries(HIVE_TITAN_STRIPS)
  .map(([name, frames]) => `${name} ${frames}`)
  .join(', ');

export const BANTEAY_CHHMAR_SHEETS = {
  ...WALL_SHEETS,
  ...QUARRY_SHEETS,
  // the Hive Titan's head and claws, a sheet of parts: his looks, then the poses of one claw (the other is
  // its mirror); a head stands on the middle of its throat (hive-titan-sheet.js)
  hiveTitan: sheet('hiveTitan.png', HIVE_TITAN_ROWS, {
    frameWidth: 244,
    frameHeight: 244,
    feetX: 122,
    feetY: 152,
  }),
};
