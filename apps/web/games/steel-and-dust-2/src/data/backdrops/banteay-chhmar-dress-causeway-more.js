import { playing, still } from './banteay-chhmar-dress-make.js';

// the causeway's own arches, serpents and loading place; made by
// concepts/stages/banteay-chhmar/scripts/bc_zone_causeway_*.py. The arches are laid over the road's tiles, down to
// the foot of the screen
export const CAUSEWAY_MORE_PIECES = {
  ...still('cz-arches-road', { sink: 96 }),
  ...still('cz-arch-terrace', { sink: 88 }),
  ...still('cz-arch-bank', { sink: 80 }),
  ...still(
    'cz-serpent cz-serpent-old cz-serpent-rail cz-bridge cz-piers cz-pier-broad cz-pier-stump',
    { behind: true },
  ),
  ...still(
    'cz-hide-sheeted cz-tea cz-basket-pegs cz-jar-ladle cz-mallet cz-coil cz-raft cz-offering cz-mooring-post',
  ),
  ...still('cz-heap-low', { sink: 1 }),
  ...still('cz-lotus-tall cz-lotus-low', { sink: 3 }),
  ...still('cz-lion', { behind: true }),
  // from the walk line down the wall
  ...still('cz-fig-root', { sink: 86 }),
  // from under a kerb
  ...still('cz-moss', { sink: 30 }),
  ...playing('cz-fern', 2, 26, { wind: true }),
  ...playing('cz-lantern', 3, 7, { lit: [[22, 12]], pool: 'middle' }),
  ...playing('cz-lamp', 3, 9, { lit: [[13, 16]], pool: 'middle' }),
  ...playing('cz-crane', 10, 9),
  ...playing('cz-tree', 2, 70, { sink: 12 }),
  ...playing('cz-myna', 3, 40),
  ...playing('cz-myna-flight', 8, 4),
  ...playing('cz-frog', 2, 16),
};
