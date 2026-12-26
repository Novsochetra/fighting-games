import { surfaceAt } from '../../data/missions/floods.js';
import { floorBelow, waterAt } from '../../sim/stage/terrain.js';

// a pot breaks on the bed under the water, where its fire would not be seen
export const shotSurface = (terrain) => (x, y) =>
  Math.min(
    floorBelow(terrain, x, y),
    waterAt(terrain, x)?.level ?? Infinity,
    surfaceAt(terrain, x) ?? Infinity,
  );
