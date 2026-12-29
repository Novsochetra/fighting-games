import { gridOf } from './26-phnom-banan-grid.js';
import { STAIR_APPROACH } from './26-phnom-banan-stair-dress.js';

const { at } = gridOf(8);

// the way to this zone from the Riverbank's end is the Riverbank's to draw, as far as half way
const FROM_RIVER = 1452;

// under the first long span: half of the islet lies on the Riverbank's side, half on the bridge's
const ISLET = [-150, 'br-islet', -88];

// each side draws what stands on the line between them, up to that line
const FIRST_TRESTLE = [at(-8.5), 'trestle-112-56'];

export const BRIDGE_APPROACH = [[-248, 'trestle-96-56'], FIRST_TRESTLE, ISLET].map(
  ([offset, ...rest]) => [offset + FROM_RIVER, ...rest],
);

// what stands under each span, seen through the open air of it
const TRESTLES = [
  FIRST_TRESTLE,
  [at(-1.5), 'trestle-80-48'],
  [at(4), 'trestle-64-48'],
  // the stage's first post goes down into the river
  [256, 'pier-stump-tall', -48],
  [at(28), 'br-treads-up'],
  [at(31), 'trestle-32-40'],
  [at(32.5), 'br-treads-down'],
  [at(37), 'trestle-96-24'],
  [at(49), 'trestle-32-40'],
  [at(52.5), 'trestle-48-40'],
];

const HEAD = [
  ISLET,
  [-106, 'br-gate'],
  [-94, 'br-lantern', 34],
  [78, 'br-jars'],
  [184, 'br-barge', -28],
  // holds up the two weak lengths where they meet
  [at(11), 'br-prop'],
];

// the floor of the stage is 48 over the landing under it
const FLOOR = 48;

const STAGE = [
  [344, 'br-house', FLOOR],
  // pulled up out of the river's way
  [330, 'br-dugout'],
];

const LOW_SPAN = [[612, 'fish-rack']];

const LAST_STUB = [[850, 'br-stall']];

export const BRIDGE_DRESS = [
  ...TRESTLES,
  ...HEAD,
  ...STAGE,
  ...LOW_SPAN,
  ...LAST_STUB,
  ...STAIR_APPROACH,
];

// moored alongside, over the posts and under the decks
export const BRIDGE_FLOATS = [
  [-20, 'br-matboat', { sink: 5, bob: 1 }],
  [848, 'br-cargo', { sink: 5, bob: 1 }],
];
