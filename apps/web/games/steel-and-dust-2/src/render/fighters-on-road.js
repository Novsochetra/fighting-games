import { drawFighters, drawHeroesOver } from './draw-fighters.js';
import { drawFloodDrift, drawFlyingBlocks, drawStandingBlocks } from './fx/flood-hazards.js';
import { drawLampRims } from './fighters/lamp-rim.js';
import { drawCoversOver } from './scene/cover-stir.js';
import { drawFighterLight } from './scene/fighter-light.js';

// a raider leaping from cover rises from behind it, so the cover is drawn again over him, and the
// heroes again over it, as they stand in front of it
export function drawFightersOnRoad(painter, { game, view, backdrop, mission, cameraX }) {
  drawFighterLight(painter, { game, backdrop, cameraX });
  drawFloodDrift(painter, { game, sheets: view.fxSheets });
  drawStandingBlocks(painter, { game, sheets: view.fxSheets });
  drawLampRims(painter, { game, view });
  drawFighters(painter, { game, view, cameraX });
  drawFlyingBlocks(painter, { game, sheets: view.fxSheets });
  if (drawCoversOver(painter, { game, tiles: backdrop?.tiles, mission })) {
    drawHeroesOver(painter, { game, view, cameraX });
  }
}
