import { floorBelow, groundAt } from '../../sim/stage/terrain.js';
import { drawnSurface, drawTerrainGround } from './terrain-ground.js';
import { clipInside, clipOutside, zoneGroundStretches } from './zone-grounds.js';

// the road follows the terrain's hills and steps, laid from the backdrop's painted cross-section,
// and a zone with a ground of its own laid from its own over its stretch, its steps faced with its
// own rock and its whole strip shown under them; a zone's ground is paving or rock, so no grass
// sways on it
export function drawGround(painter, { cameraX, colors, tick, terrain, backdrop, mission }) {
  const surfaceAt = (x) => groundAt(terrain, x);
  const { ground: texture, cliff, deep, zoneGrounds } = backdrop ?? {};
  const road = { cameraX, tick, surfaceAt, cliff, deep };
  const stretches = mission ? zoneGroundStretches(mission, zoneGrounds, cameraX) : [];
  if (!stretches.length) {
    drawTerrainGround(painter, { ...road, colors, texture });

    return;
  }

  const { context } = painter;
  context.save();
  clipOutside(context, stretches, cameraX);
  drawTerrainGround(painter, { ...road, colors, texture });
  context.restore();

  for (const stretch of stretches) {
    context.save();
    clipInside(context, stretch);
    drawTerrainGround(painter, {
      ...road,
      colors: { ...colors, grass: null },
      texture: stretch.texture,
      cliff: stretch.texture.cliff,
      deep: null,
    });
    context.restore();
  }
}

// what the light from straight overhead meets in each column: a deck over the road there, or the
// road's turf as it is drawn
export function floorUnderSky(terrain, backdrop) {
  const { ground: texture, cliff } = backdrop ?? {};
  const turfAt = drawnSurface((x) => groundAt(terrain, x), { texture, cliff });

  return (x) => {
    const floor = floorBelow(terrain, x, -Infinity);

    return floor < groundAt(terrain, x) ? floor : turfAt(x);
  };
}
