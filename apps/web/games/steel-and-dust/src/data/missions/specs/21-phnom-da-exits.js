import { gridOf } from './21-phnom-da-grid.js';

const { at: cut } = gridOf(0);
const { at: cave } = gridOf(4);
const { at: terraces } = gridOf(8);
const { at: court } = gridOf(12);

// the yard's plank cover, over the old shaft: it lands him on the cave's heap of planks, whose
// ground is level from the zone's wall to offset 116
export const CUT_EXIT = {
  kind: 'fall',
  at: cut(65),
  width: 80,
  arriveAt: 16,
  ride: 156,
  brace: 40,
  ease: [14, 22],
  midFloor: 112,
  driftOver: [0.24, 0.76],
  standAboard: true,
  art: 'pdShaftFall',
};

// the raiders' hoist: level ground under it in the cave from block 61 to 67, and on the terraces
// from their wall to offset 168
export const CAVE_EXIT = {
  kind: 'lift',
  at: cave(61),
  width: 112,
  arriveAt: terraces(1),
  ride: 560,
  brace: 30,
  ease: [50, 60],
  midFloor: 152,
  board: 16,
  driftOver: [0.2, 0.78],
  standAboard: true,
  // it comes up before the terrace's own arch and spouts, through no hole of its own
  opening: false,
  art: 'pdHoist',
  fights: [
    { at: 0.22, kinds: ['diver', 'diver'], from: 'water', first: 'left' },
    { at: 0.52, kinds: ['scrapper', 'poler', 'knife'], from: 'ledge', first: 'right' },
  ],
};

// the scaffold's roped stage, up the last wall to the tower's court
export const TERRACES_EXIT = {
  kind: 'lift',
  at: terraces(68),
  width: 48,
  arriveAt: court(0),
  ride: 210,
  brace: 24,
  ease: [30, 40],
  driftOver: [0.1, 0.9],
  standAboard: true,
  art: 'pdScaffoldTop',
};
