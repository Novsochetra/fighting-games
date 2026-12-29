import { DEEP_EXIT_DRESS } from './26-phnom-banan-exits.js';
import { gridOf } from './26-phnom-banan-grid.js';

const { at } = gridOf(4);

// a slice of what the rock wears reaches from the picture's top to its foot, which lies 32 under rise 0:
// `rise` is that of the floor its left edge stands on
const slice = (offset, piece, rise) => [offset, piece, -32 - rise];

// what grows down out of the roof, its own stone sunk in it: `[offset, piece, where]` for a piece
// `tall` px tall under a roof at rise `under`, over a floor at `floor`
const SUNK = 9;
const fromRoof = (offset, [piece, tall], { under, floor }) => [
  offset,
  piece,
  under + SUNK - tall - floor,
];

const SLEEPERS = {
  row: ['dp-sleepers-row', 38],
  dozen: ['dp-sleepers-dozen', 44],
  great: ['dp-sleepers-great', 48],
};
// their crystals' light is the air's (phnom-banan-air-deep.js)
const HANGING = { aqua: ['dp-crystal-aqua-hang', 50], honey: ['dp-crystal-honey-hang', 52] };

const ROCK = [
  slice(672, 'dp-bay', 56),
  slice(-300, 'dp-teeth-0', 16),
  slice(184, 'dp-teeth-1', 16),
  slice(668, 'dp-teeth-2', 56),
  slice(at(10) - 2, 'dp-boardwalk', 40),
];

const ROOF = [
  fromRoof(at(6) + 6, SLEEPERS.dozen, { under: 144, floor: 16 }),
  fromRoof(at(15), SLEEPERS.great, { under: 152, floor: 16 }),
  fromRoof(at(38) + 8, SLEEPERS.row, { under: 136, floor: 56 }),
  fromRoof(at(44), HANGING.aqua, { under: 144, floor: 40 }),
  fromRoof(at(48), HANGING.honey, { under: 128, floor: 8 }),
  fromRoof(at(52) + 8, SLEEPERS.great, { under: 144, floor: 32 }),
];

const FLOOR = [
  [at(1), 'dp-spire-c-wet', 0],
  [at(5), 'dp-spire-a-wet', 0],
  [at(30), 'dp-spire-g', 0],
  // rocks where the stone of the piers goes down into the river
  [462, 'dp-rocks-round', -72],
  [624, 'dp-rocks-round', -80],
];

const PASSAGE = [
  [at(46), 'dp-crystal-aqua-great', 0],
  [at(47) + 14, 'dp-crystal-aqua-fan', 0],
  [at(49), 'dp-crystal-honey-tall', 0],
  [at(45) + 6, 'dp-crystal-aqua-small', 0],
];

const CAMP = [
  // the ropes of the hung deck go over it
  [at(46) + 14, 'dp-mine-beam', 115],
  [at(53) + 8, 'dp-mine-rail', 0],
  [at(52), 'dp-mine-prop', 0],
  [at(59) + 10, 'dp-crystal-aqua-fan', 0],
  [at(65), 'dp-crystal-honey-tall', 0],
];

// `[offset, piece, where]` each, from the zone's left wall
export const DEEP_DRESS = [...ROCK, ...ROOF, ...FLOOR, ...PASSAGE, ...CAMP, ...DEEP_EXIT_DRESS];
