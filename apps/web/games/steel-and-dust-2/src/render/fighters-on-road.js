import { drawFighters, drawHeroesOver, drawLootOnRoad } from './draw-fighters.js';
import { drawFloodDrift, drawFlyingBlocks, drawStandingBlocks } from './fx/flood-hazards.js';
import { drawLampRims } from './fighters/lamp-rim.js';
import { drawApOnStone } from './fighters/ap-on-stone.js';
import { drawApThornLight } from './fighters/ap-thorn-light.js';
import { drawCourtDusk } from './scene/court-dusk.js';
import { drawCoversOver } from './scene/cover-stir.js';
import { drawFighterLight } from './scene/fighter-light.js';

// a raider leaping from cover rises from behind it, so the cover is drawn again over him, and the
// heroes again over it, as they stand in front of it. On a ride the heroes are drawn apart, and only
// the loot the zone keeps goes by with it (`riders` false)
export function drawFightersOnRoad(painter, { riders = true, ...scene }) {
  const { game, view, backdrop, mission, cameraX } = scene;
  if (!riders) {
    drawLootOnRoad(painter, { game, view, cameraX });

    return;
  }

  drawCourtDusk(painter, { game, backdrop, mission, cameraX });
  drawApOnStone(painter, { game, backdrop, mission });
  drawApThornLight(painter, { game, sheets: view.lakeSheets });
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
