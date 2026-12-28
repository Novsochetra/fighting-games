import { playing, still } from './banteay-chhmar-dress-make.js';

// `myna-0..2` and `myna-flight-0..7` are the tell; made by concepts/stages/banteay-chhmar/scripts/bc_dress_morning.py
export const BARAY_PIECES = {
  ...still(`
    br-house br-house-dark br-palm-tall hide-boat hide-cart br-lotus-dry br-basket-stack
    br-jar-lidded br-rice-tray br-winnow br-mortar br-shells br-marigold-pot br-roots-short`),
  ...still('br-pebbles-few', { sink: 1 }),
  ...still('br-tree br-cracks-wide', { sink: 2 }),
  ...playing('br-marigolds', 2, 20, { wind: true }),
  ...playing('br-dove', 2, 40),
  ...playing('br-woman-hearth', 2, 40, { behind: true }),
  ...playing('br-girl-points br-boy-bowl br-grandmother', 2, 55, { behind: true }),
  ...playing('br-kitchen', 3, 8, { lit: [[35, 52]] }),
  ...playing('br-tuft br-tuft-low br-tuft-green', 3, 20, { sink: 1, wind: true }),
  ...playing('myna', 3, 40),
  ...playing('br-shrine', 4, 8, { behind: true, lit: [[10, 17]] }),
  ...playing('br-silk', 4, 24),
  ...playing('br-frog', 4, 30),
  ...playing('myna-flight', 8, 4),
};
