import { still } from './neak-pean-dress-make.js';
import { NEAK_PEAN_POOLS_SCENE_DRESS } from './neak-pean-dress-pools-scene.js';
import { NEAK_PEAN_POOLS_WATER_DRESS } from './neak-pean-dress-pools-water.js';

export const NEAK_PEAN_POOLS_DRESS = {
  ...still('pl-moss pl-jug pl-fern-wide'),
  ...NEAK_PEAN_POOLS_WATER_DRESS,
  ...NEAK_PEAN_POOLS_SCENE_DRESS,
};
