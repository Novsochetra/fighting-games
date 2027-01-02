import { CAVE_FX } from './phnom-kulen-air-cave.js';
import { ELEPHANT_FX } from './phnom-kulen-air-elephant.js';
import { FALLS_FX } from './phnom-kulen-air-falls.js';
import { RIVER_FX } from './phnom-kulen-air-river.js';
import { TRAIL_FX } from './phnom-kulen-air-trail.js';
import { CAVE_SCENE } from './phnom-kulen-scene-cave.js';
import { CROWN_SCENE } from './phnom-kulen-scene-crown.js';
import { ELEPHANT_SCENE } from './phnom-kulen-scene-elephant.js';
import { FALLS_SCENE } from './phnom-kulen-scene-falls.js';
import { RIVER_SCENE } from './phnom-kulen-scene-river.js';
import { TRAIL_SCENE } from './phnom-kulen-scene-trail.js';

export const PHNOM_KULEN_SCENES = {
  trail: TRAIL_SCENE,
  river: RIVER_SCENE,
  cave: CAVE_SCENE,
  falls: FALLS_SCENE,
  elephant: ELEPHANT_SCENE,
  crown: CROWN_SCENE,
};

// what moves in their air, in the folder's `fx/`
export const PHNOM_KULEN_FX = [...TRAIL_FX, ...RIVER_FX, ...CAVE_FX, ...FALLS_FX, ...ELEPHANT_FX];
