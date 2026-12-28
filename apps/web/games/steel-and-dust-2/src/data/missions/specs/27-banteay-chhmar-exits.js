import { gridOf } from './27-banteay-chhmar-grid.js';

const { at: gallery } = gridOf(0);
const { at: yard } = gridOf(4);
const { at: heart } = gridOf(8);

// level ground lies under it on the wall from block 85 on, and in the yard from the zone's wall to block 7
export const GALLERY_EXIT = {
  kind: 'lift',
  down: true,
  at: gallery(88),
  width: 80,
  arriveAt: yard(1),
  ride: 520,
  brace: 30,
  ease: [44, 60],
  board: 16,
  driftOver: [0.2, 0.8],
  standAboard: true,
  opening: false,
  art: 'bcRopeway',
  fights: [{ at: 0.5, kinds: ['knife', 'grunt'], from: 'ledge', first: 'right' }],
};

// the wheel hoist: level ground lies under it in the yard from block 65 on, and in the heart from the zone's
// wall to block 6
export const YARD_EXIT = {
  kind: 'lift',
  at: yard(65),
  width: 96,
  arriveAt: heart(0),
  ride: 600,
  brace: 30,
  ease: [50, 60],
  board: 16,
  driftOver: [0.2, 0.8],
  standAboard: true,
  opening: false,
  art: 'bcIncline',
  fights: [{ at: 0.5, kinds: ['sawyer', 'knife'], from: 'ledge', first: 'left' }],
};

// what the yard's two ends add to its dressing, `[offset, piece, where]` each: the great wall he came down
// along, over its first screen
export const YARD_ENTRY_DRESS = [[0, 'great-wall-foot', -2]];

// the fallen heap he goes up along, over its last
export const YARD_EXIT_DRESS = [[672, 'great-heap-foot', 36]];
