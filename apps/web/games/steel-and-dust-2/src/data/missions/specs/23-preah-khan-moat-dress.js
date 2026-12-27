import { onLakeBed } from '../lakes.js';

const NEAR_QUAY = [
  // the wall over the water is seen in its opening as he comes up to it (the scene's `far-bank`). Its foot is
  // behind the terrace: at its full height its crest is behind the clock
  [-108, 'water-gate', 'behind', -16],
  // the road past the last tower, the terrace and the quay to the raft: its slabs are the ground's own steps
  [-328, 'near-road', -40],
  // down to the water's level, 37 rows under the terrace
  [-104, 'drain-water', 'behind', -37],
  [-104, 'drain-flow', -37],
  [-36, 'step-lamp'],
  [-20, 'step-lamp'],
];

const FAR_QUAY = [
  // from the lake's end to under the first stones of the court's terrace. What stands past 726 is drawn from that zone's list
  // alone, so both lay the terrace, on the same column and row
  [468, 'far-quay', -24],
  [719, 'terrace', -64],
  [596, 'heron', 1],
];

// a foot's rise over the road's line, for what stands in the water: its surface is at -14 by the raft,
// higher the farther off
const WATER = [
  // the last post of the causeway, where the raiders kept a jar dry: its slab is 31 over the line. Under its foot is its
  // likeness in the water
  [374, 'stump-painted', -23],
];

export const MOAT_DRESS = [
  ...NEAR_QUAY,
  ...WATER.map(([offset, name, rise]) => [offset, name, onLakeBed(rise)]),
  ...FAR_QUAY,
];

// the galleries' own half of the road to the moat, by their offsets: only their list can stand it there. The tower stands
// on the column where the two skies change, and the road's slabs lie over its foot
export const LAST_TOWER = [
  [1032, 'last-tower', 'behind'],
  [1035, 'cups-three', 'behind', 24],
  [932, 'near-road', -40],
];
