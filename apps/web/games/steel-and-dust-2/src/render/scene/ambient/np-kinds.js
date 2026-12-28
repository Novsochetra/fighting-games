import { drawNpIsland } from './np-island/index.js';
import { drawNpLife } from './np-life.js';
import { drawNpRefill } from './np-refill.js';
import { drawLakeLanes } from '../gallop/lake-lanes.js';

export const NEAK_PEAN_AMBIENT = {
  npIsland: { draw: drawNpIsland, color: 'cisternWater' },
  npLife: { draw: drawNpLife, color: null },
  npRefill: { draw: drawNpRefill, color: null },
  lakeLanes: { draw: drawLakeLanes, color: null },
};
