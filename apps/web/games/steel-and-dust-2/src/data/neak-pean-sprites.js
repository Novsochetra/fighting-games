import { CLEAR_WATER_SPRITES } from './clear-water-sprites.js';
import { GALLOP_SPRITES } from './gallop-sprites.js';

// Neak Pean's fish, its Gallop, and its jars, stakes and falling boardwalk in the lake's frames, made by
// np_small_breakables.py, np_fence.py and np_zone_causeway_bamboo.py of concepts/stages/neak-pean/scripts/
export const NEAK_PEAN_SPRITES = {
  ...CLEAR_WATER_SPRITES,
  ...GALLOP_SPRITES,
  npBreakables: {
    file: 'np-breakables.png',
    frameWidth: 48,
    frameHeight: 30,
    frames: 10,
    anchorX: 24,
    anchorY: 29,
  },
  npFence: {
    file: 'np-fence.png',
    frameWidth: 52,
    frameHeight: 62,
    frames: 3,
    anchorX: 26,
    anchorY: 61,
  },
  npPlanks: {
    file: 'np-planks.png',
    frameWidth: 80,
    frameHeight: 87,
    frames: 3,
    anchorX: 40,
    anchorY: 8,
  },
};
