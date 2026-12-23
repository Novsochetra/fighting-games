import { findLast } from '../../../lib/lists.js';

// the causeway's floors, [column, rise]
export const CAUSEWAY_GROUND = [
  // the stair up off the bank; the title screen stands on the road before it, which stays level
  [0, 8],
  [1, 16],
  [2, 24],
  // the bay whose columns gave way: its slabs lie just over the water
  [9, 16],
  [10, 8],
  [14, 16],
  [15, 24],
  // the broken end, tipped up over the first breach
  [19, 32],
  // the cross-shaped terrace on its first pier, past the breach
  [26, 32],
  [27, 40],
  // the vaults under the gate house (TERRACE over them), sunk in the middle till the moat stands in them
  [30, -8],
  [33, -16],
  [37, -8],
  // its second pier, and down
  [41, 32],
  [42, 24],
  [43, 16],
  // the raiders' camp, past the second breach; the bare column stays when the old span over it drops
  [46, 8],
  [47, 16],
  // the bay whose vault has fallen in (HANGING_SLAB over it): its floor, a hand over the water, where the last fight is
  [51, -8],
  // the head of the old landing, and the ferry's stage that leans on it
  [58.1, 0],
];

// the terrace over its vaults, and the slab that still hangs over the bay: [first column, past the last, rise]
export const TERRACE = [30, 41, 40];
export const HANGING_SLAB = [55, 57, 40];

// where the road is one painting of its own (`moat-road`), so the kit lays none: from the mission's first
// column to the end of the ferry's stage
export const STAGE_END = 72;
const PAINTED = [-19, STAGE_END];
const BREACHES = [
  [21, 26],
  [44, 46],
  [47, 48],
];

const isOpen = (column) => BREACHES.some(([from, to]) => column >= from && column < to);
export const riseAt = (column) => findLast(CAUSEWAY_GROUND, ([from]) => from <= column)?.[1] ?? 0;

// [column, past it, its own rise]: an underside on the walk line takes the kit's picture away whole
export const CAUSEWAY_HOLLOWS = Array.from(
  { length: PAINTED[1] - PAINTED[0] },
  (_, i) => PAINTED[0] + i,
)
  .filter((column) => !isOpen(column))
  .map((column) => [column, column + 1, riseAt(column + 0.5)]);

// the gate house's picture: its left edge and its width; the rises over the terrace it stands on of its
// ridge and of the stones at both ends of its roof (SLOPE in
// concepts/stages/beng-mealea/scripts/bm_scene_causeway_gate.py); and what fell off it, a step up to them
const FLOOR = TERRACE[2];
const GATE = { left: 462, width: 188, ridge: { in: 30, rise: 82 }, eaves: { in: 2, rise: 67 } };
const EAVE_WIDTH = GATE.ridge.in - GATE.eaves.in;
const STEP = 28;

export const EAVE_RISE = FLOOR + GATE.eaves.rise;

export const onGate = () => [
  { at: 443, width: 26, top: FLOOR + STEP, kind: 'bmFallen' },
  { at: 636, width: 24, top: FLOOR + STEP - 1, kind: 'bmDrum' },
  { at: GATE.left + GATE.eaves.in, width: EAVE_WIDTH, top: EAVE_RISE, kind: 'bmEaveLeft' },
  {
    at: GATE.left + GATE.width - GATE.ridge.in,
    width: EAVE_WIDTH,
    top: EAVE_RISE,
    kind: 'bmEaveRight',
  },
  {
    at: GATE.left + GATE.ridge.in,
    width: GATE.width - 2 * GATE.ridge.in,
    top: FLOOR + GATE.ridge.rise,
    kind: 'bmGate',
    roof: true,
  },
];
