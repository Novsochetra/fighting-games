import { gridOf } from './26-phnom-banan-grid.js';

const deep = gridOf(4).at;
const towers = gridOf(8).at;

// the bats wake once as he comes down among them, so he learns what they do with nobody to fight; then
// they come over the two fights that follow, and whenever a Gong Bearer calls them
export const DEEP_STREAM = {
  // the still time is three times as long as the storm
  first: 620,
  every: 1320,
  lasts: 150,
  waves: [1, 2],
  calls: [{ at: deep(17), lasts: 120 }],
};

export const DEEP_FIRES = [
  { x: deep(18) + 8, kind: 'torch' },
  { x: deep(29), kind: 'torch' },
  { x: deep(41), kind: 'torch' },
  { x: deep(58), kind: 'torch' },
];

// high over the last fight they only cross the sky: the weight of things is his alone there
export const TOWERS_STREAM = { first: 640, every: 1020, lasts: 190, sky: true };

// each stands in a gap between two towers, the low one in the court before the great one, and the last
// beside the gate tower's doorway, not in it
export const TOWERS_FIRES = [
  { x: towers(6) + 13, kind: 'pedestal' },
  { x: towers(11) + 2, kind: 'altar' },
  { x: towers(22) + 4, kind: 'pedestal' },
];
