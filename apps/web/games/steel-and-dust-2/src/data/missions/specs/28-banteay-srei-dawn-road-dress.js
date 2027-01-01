import { gridOf } from './28-banteay-srei-dawn-grid.js';

const { at } = gridOf(4);

// the hamlet's yard: one house to look at, the path under it left clear
const HAMLET = [
  [at(3) + 4, 'yard-house', 'behind'],
  [at(4) + 6, 'yard-lamp', 'top', 32],
  [at(-13) - 2, 'yard-washing', 'top'],
  [at(-10) - 6, 'yard-stove', 'top'],
  [at(-1) + 2, 'yard-jars', 'top'],
  [at(7) + 1, 'yard-basket', 'top'],
  [at(-7) - 2, 'yard-tuft-0', 'top'],
  [at(9), 'yard-tuft-2', 'top'],
  [at(12) + 8, 'yard-tuft-3', 'top'],
];

// the drain's lamp, the cart left on the dike, and the sluice, whose great wheel turns in the air's loops
const DIKE = [
  // it runs on behind the dike, so the walk ends on the road and never in the air
  [at(26) - 70, 'road-drain', 'behind', -2],
  [at(20) + 1, 'road-lamp', 19],
  [at(29) + 8, 'road-cart', 'top'],
  [at(30), 'road-lotus', 'behind', -72],
  [at(36) + 8, 'road-stand', 'behind'],
  [at(38), 'road-traps', 'ground'],
];

const SUGAR_CAMP = [
  [at(48) + 8, 'road-shelter', 'top'],
  [at(47) + 4, 'road-oven', 'top'],
  [at(51), 'road-pots', 'top'],
  [at(44) + 4, 'road-tubes', 'top'],
  [at(48), 'road-boat', 'behind', -84],
];

const BIG_STACK = 947;
const LOW_STACK = 1022;
const STONE_YARD = [
  [BIG_STACK, 'road-stack', 'ground'],
  [LOW_STACK, 'road-stack-low', 'ground'],
];

// what the old road was filled up with, looking out of its cut sides
const FINDS = [
  [at(-3), 'road-find-lintel', -33],
  [at(26) + 2, 'road-find-jar', -74],
  [at(42) + 6, 'road-find-lamp', -84],
  [at(54) + 2, 'road-find-millstone', -72],
  [at(60), 'road-find-shells', -44],
  [at(66), 'road-find-pillars', -44],
];

// the Causeway's first stones lie on the last of this road, by their left edge
const FIRST_STONES = [
  [1160, 'way-wall-window', 'behind', -2],
  [1174, 'way-straw-high', 'ground', -1],
  [1276, 'way-bud-fallen', 'ground', -1],
];

export const ROAD_DRESS = [
  ...HAMLET,
  ...DIKE,
  ...SUGAR_CAMP,
  ...STONE_YARD,
  ...FINDS,
  ...FIRST_STONES,
];

// a bench to step up from, and the house's own boards: a second road over the yard
const BENCH = 24;
const PORCH = 57;
// over the stone yard one goes from stack to stack
export const ROAD_DECKS = [
  { at: at(-6) - 8, width: 64, top: BENCH, kind: 'sdBench64', roof: true },
  { at: at(-2) - 2, width: 172, top: PORCH, kind: 'sdPorch172', roof: true },
  { at: BIG_STACK - 24, width: 48, top: 64, kind: 'sdStack48', roof: true },
  { at: LOW_STACK - 20, width: 40, top: 46, kind: 'sdStack40', roof: true },
];
