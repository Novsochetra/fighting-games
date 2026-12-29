import { gridOf } from './26-phnom-banan-grid.js';

const { at: shrine } = gridOf(0);
const { at: deep } = gridOf(4);
const { at: towers } = gridOf(8);

// the diggers' planks over the hollow floor: level ground under them in the cave from block 60 on,
// and where he lands in the Deep from the zone's wall to block 6
export const SHRINE_EXIT = {
  kind: 'fall',
  at: shrine(64),
  width: 80,
  arriveAt: deep(1),
  ride: 206,
  brace: 56,
  ease: [14, 24],
  midFloor: 120,
  driftOver: [0.24, 0.76],
  standAboard: true,
  art: 'pbFall',
};

// the guano miners' hoist up the chimney: level ground under it in the Deep from block 59 on, and
// it comes up through its own opening in the paving of the summit
export const DEEP_EXIT = {
  kind: 'lift',
  at: deep(66),
  width: 80,
  arriveAt: towers(1),
  ride: 960,
  brace: 30,
  // it slows long before the top, so the evening opens over the rim as slowly as it can
  ease: [50, 300],
  midFloor: 144,
  board: 16,
  driftOver: [0.2, 0.78],
  standAboard: true,
  art: 'pbHoist',
  // two raiders off the timber landing at the ride's one stop, its floor level with the deck
  fights: [{ at: 0.42, kinds: ['hanger', 'scrapper'], from: 'ledge', first: 'left', seen: true }],
};

// what stands and hangs where the fall and the hoist end, `[offset, piece, where]` as in a zone's own
// list
export const DEEP_EXIT_DRESS = [
  [deep(0) + 54, 'pb-fall-mouth', 'sky'],
  [deep(66) + 40, 'pb-hoist-foot', 'sky'],
  [deep(66) + 40, 'pb-hoist-posts'],
];
export const TOWERS_ARRIVAL_DRESS = [[towers(1) + 40, 'pb-well-crane']];
