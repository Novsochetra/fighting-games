// the river bank's dressing, cut and listed by concepts/stages/phnom-banan/scripts/pb_dress_day.py
import { playing, still } from './phnom-banan-dress-make.js';

export const PHNOM_BANAN_RIVER_DRESS = {
  ...still('rain-tree', { behind: true, sink: 4 }),
  ...still(`fish-rack`, { sink: 1 }),
  ...still('mooring-pole', { sink: 2 }),
  ...playing('bank-grass-low', 4, 30, { sink: 1 }),
  ...playing('bank-grass', 4, 30, { sink: 2 }),
};
