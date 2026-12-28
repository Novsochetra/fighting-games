import { playing, still } from './banteay-chhmar-dress-make.js';

// made by concepts/stages/banteay-chhmar/scripts/bc_dress_morning.py
export const CAUSEWAY_PIECES = {
  ...still('hide-sledge'),
  ...playing('cw-tuft cw-sedge', 3, 20, { sink: 1, wind: true }),
};
