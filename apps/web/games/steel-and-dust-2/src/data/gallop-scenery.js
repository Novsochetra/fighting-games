// what changes in the Gallop's scenery as the raft goes on

// the lanes of the lake's ripples (`gallop-lanes.png`, np_gallop_lake.py): the horizon's row, the row
// the raft lies in, and how many rows each lane has, from the horizon down
export const LAKE_LANES = {
  horizon: 96,
  foot: 196,
  rows: [2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10],
  // the sun's road: its column on the screen and half its width, on the horizon and before the raft;
  // the strokes that shine in it lie so many rows further down the sheet than the quiet ones
  road: { at: 72, half: [9, 34], lit: 98 },
};

// the island stands at one of three true sizes (assets gallop-isle0..2); `ofBeat` says which in each
// beat. It changes while a tree passes across it: the tree comes from screen column `from`, goes
// `rate` px for every px of the way, and the island behind it is swapped as its trunk or crown passes the
// tower, `behind`. `waits` is how much of the way into its beat it comes, so the palms have the lake to
// themselves once the canoe is astern
export const ISLE = {
  ofBeat: [0, 0, 1, 1, 2, 2],
  waits: [0, 0, 0, 0, 290, 0],
  behind: [338, 354],
  ...{ from: 510, rate: 1.1, gone: -140 },
};

// the great tree on the ruined gate of the far bank, from the zone's left wall: its trunk and crown hide
// all but a strip of sky, so one scene ends behind it and the next begins (np_gallop_gate.py)
export const GATE_TREE = 1578;

// and the tree on the old landing before the lake, behind whose trunk the Edge's scene ends: its place from
// the left wall of either zone, and how far over the road its foot is, behind the heap of stones
export const FIRST_TREE = { fromEdge: 1226, fromGallop: -226, up: 13 };

// the passing trees: their waterline, how much of their foot is under it, and where the water breaks
// round each (as in gallop-fields.js)
export const COVER = {
  y: 172,
  sunk: [9, 11],
  feet: [
    [[-13, 170]],
    [
      [-63, 94],
      [58, 108],
    ],
  ],
};

// where the lake lies against the raft's jars, on the side nearer the viewer
export const WATERLINE = 198;

// air rising over a diver: where on the water, how far apart and how quick
export const BUBBLES = { y: 199, spread: 11, count: 9, rise: 30 };
// and the rings it leaves on the water: ticks each takes to spread, and how far
export const RING = { every: 30, half: 14 };

// the foam the raft leaves astern (np_water_raft.py): how much of the way each of its frames takes, as
// the painter's crests fall back so far from one to the next, how far inside the stern it begins and
// the row it lies on
export const WAKE = { step: 10, frames: 5, inside: 8, y: 199 };
