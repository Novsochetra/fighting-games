import { drawWaders } from './fighters/wading.js';
import { drawReedsAhead } from './fx/lurkers.js';
import { drawBehindDecks } from './scene/boat-lanes.js';
import { drawBoatMirrors } from './scene/boat-mirrors.js';
import { drawFloodBefore, drawFloodBehind } from './scene/clear-water/draw-water.js';
import { drawFerryRipples } from './scene/ferry-rope.js';
import { drawGallop } from './scene/gallop/draw-gallop.js';
import { drawLake, drawLakeFront } from './scene/lake.js';
import { drawStillWakes } from './scene/lake-water.js';
import { drawMoats } from './scene/moats.js';

// the lake behind the boats, then the water a moat shows: the water lies behind the road, so each
// bank's rock face stands over its edge and runs on down into it, and so does who wades in it
export function drawWaterBehind(painter, { game, view, palette, waterScene, flooded, riders }) {
  drawLake(painter, waterScene);
  drawStillWakes(painter, { game, cameraX: waterScene.cameraX });
  drawBehindDecks(painter, { game, cameraX: waterScene.cameraX });
  drawFloodBehind(painter, flooded);
  drawMoats(painter, {
    water: waterScene.water,
    cameraX: waterScene.cameraX,
    tick: waterScene.tick,
    glints: palette.ambient.glints,
    gully: waterScene.gully,
    summons: game.summons,
    sheets: view.fxSheets,
  });
  if (riders) {
    drawWaders(painter, { ...flooded, view });
  }

  drawGallop(painter, flooded, 'lake');
}

// the water that lies over who stands in it, and what grows or parts on it
export function drawWaterBefore(painter, { view, waterScene, flooded }) {
  const { game, mission, cameraX } = flooded;
  const { landings } = mission;
  const { boats, tickCount: tick } = game;

  drawLakeFront(painter, waterScene);
  drawBoatMirrors(painter, { boats, sheets: view.boatSheets, cameraX, tick });
  drawFloodBefore(painter, flooded);
  drawGallop(painter, flooded, 'front');
  drawFerryRipples(painter, { boats, landings, cameraX, tick });
  drawReedsAhead(painter, { game, mission, sheets: view.fxSheets, cameraX });
}
