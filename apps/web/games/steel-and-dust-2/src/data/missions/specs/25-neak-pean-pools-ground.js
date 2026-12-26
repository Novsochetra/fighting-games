import { archOf } from '../hollow-shapes.js';
import { gridOf } from './25-neak-pean-grid.js';

const { at, floors } = gridOf(0);

// each pool goes down in steps to a bed of its own, and stands at a height of its own
export const BED = 0;
export const FULL = 48;

const LANE = [
  // the sunken lane under the great root, and the shore's old paving
  [-8, 40],
  [-7, 32],
  [-6, 24],
  [-2, 32],
  [-1, 40],
  [0, 48],
  [3, 56],
  [4, 64],
];

const FULL_POOL = [
  [12, 40],
  [13, BED],
  [22, 24],
];

const DRY_POOL = [
  // the dividing wall, the garden's highest stone, sheer over the emptied bed
  [23, 72],
  [25, 96],
  [28, BED],
  [38, 16],
  [40, 40],
  [41, 64],
];

const CENTRAL_POOL = [
  [45, 32],
  [46, BED],
  [57, 32],
];

const CAMP = [
  // the last pool's kerb, its corner slid into the water, where the stone horse lies; and beside it
  // the raiders' camp
  [58, 56],
  [59, 72],
  [63, 64],
];

export const POOLS_GROUND = floors({ from: 48, to: 1152 }, [
  ...LANE,
  ...FULL_POOL,
  ...DRY_POOL,
  ...CENTRAL_POOL,
  ...CAMP,
]);

export const POOLS_HOLLOWS = [
  // the vault under the first chapel, open to the lake
  ...archOf(at(4), at(8), { spring: 16, crown: 40 }),
];

export const POOLS_PLATFORMS = [
  // the great root, walked on over the lane
  { at: at(-8), width: 128, top: 88, kind: 'poolRoot', roof: true },
  // the raiders' dredging stage, its arm out over the gap
  { at: at(13), width: 112, top: 88, kind: 'poolDredge', solid: true },
  // the bamboo bridge let down over the emptied pool, open at its end where the steps come up
  { at: at(28), width: 48, top: 80, kind: 'poolBridgeA', roof: true },
  { at: at(31), width: 80, top: 72, kind: 'poolBridgeB', roof: true },
  { at: at(36), width: 48, top: 64, kind: 'poolBridgeC', roof: true },
  // two stone lotuses in the central pool, low, so that both nagas stand free over them
  { at: at(48), width: 32, top: 56, kind: 'poolLotusLeft', solid: true },
  { at: at(53), width: 32, top: 56, kind: 'poolLotusRight', solid: true },
];
