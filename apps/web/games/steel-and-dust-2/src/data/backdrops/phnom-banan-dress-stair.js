// the naga stair and cliff path's dressing, cut and listed by concepts/stages/phnom-banan/scripts/pb_dress_day.py
import { playing, still } from './phnom-banan-dress-make.js';

export const PHNOM_BANAN_STAIR_DRESS = {
  ...still(`raider-gong bedrolls`, { sink: 1 }),
  ...playing('torch', 4, 6, { lit: [[5, 6]] }),
  ...playing('offering-tray', 4, 9, { sink: 1, lit: [[42, 18]] }),
};
