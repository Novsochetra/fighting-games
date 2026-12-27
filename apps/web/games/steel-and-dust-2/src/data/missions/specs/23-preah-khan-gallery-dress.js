import { GALLERY_EAST } from './23-preah-khan-gallery-east.js';
import { GALLERY_WEST } from './23-preah-khan-gallery-west.js';
import { LAST_TOWER } from './23-preah-khan-moat-dress.js';
import { HALL_END } from './23-preah-khan-wall-end.js';

// The Split Tower: ChatGPT's own stones, cut and laid by `pk_hall_painted.py`, which prints these lines. First what is seen
// in the split, then the tower's halves, the walls of the two halls over its feet with their window, pillars and lamp, and
// before all of it the empty pedestal
const SPLIT_TOWER = [
  [529, 'split-cell', 'behind', 4],
  [491, 'split-west', 'behind', -4],
  [567, 'split-east', 'behind', -4],
  [440, 'low-wall-west', 'behind', -4],
  [612, 'low-wall-east', 'behind', -4],
  [429, 'low-window', 'behind', 16],
  [396, 'pillar-tall-west', 'behind'],
  [462, 'pillar-tall-east', 'behind'],
  [597, 'pillar-short-west', 'behind'],
  [645, 'pillar-short-east', 'behind'],
  [622, 'oil-bracket', 'behind', 39],
  [529, 'split-seat', 'behind'],
];

// what he walks on there: the heap out of the bay, the halls' floor, the first stone of the stair up to the court
const TOWER_FLOOR = [
  [355, 'low-heap', -65],
  [448, 'low-kerb-west', -7],
  [600, 'low-kerb-east', -7],
  [670, 'court-first-step', -43],
];

// on the arm of the raiders' second hoist, over the bay
const BAY = [[304, 'myna-rest', 107]];

export const GALLERY_DRESS = [
  ...HALL_END,
  ...GALLERY_WEST,
  // before the tower's floor, whose last stone lies over the first of the court's stair
  ...GALLERY_EAST,
  ...SPLIT_TOWER,
  ...TOWER_FLOOR,
  ...BAY,
  // 960 to 1110: the moat's things on this zone's half of the road
  ...LAST_TOWER,
];
