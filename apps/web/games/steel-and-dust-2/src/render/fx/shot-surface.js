import { surfaceAt } from '../../data/missions/floods.js';
import { POOL_LEVEL, standsInWater } from '../../data/missions/moats.js';
import { floorBelow, waterAt } from '../../sim/stage/terrain.js';

// a pot breaks on the bed under the water, where its fire would not be seen
export function shotSurface(terrain, mission = {}) {
  return (x, y) => {
    const floor = floorBelow(terrain, x, y);
    if (standsInWater(mission, { x, floor })) {
      return POOL_LEVEL;
    }

    const water = waterAt(terrain, x)?.level ?? Infinity;

    return Math.min(floor, water, surfaceAt(terrain, x) ?? Infinity);
  };
}
