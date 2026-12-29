import {
  drawFighters,
  drawHeroesOver,
  drawLootOnRoad,
  drawOneFighter,
  drawRiders,
} from './draw-fighters.js';
import { drawFloodDrift, drawFlyingBlocks, drawStandingBlocks } from './fx/flood-hazards.js';
import { drawLampRims } from './fighters/lamp-rim.js';
import { drawApOnStone } from './fighters/ap-on-stone.js';
import { drawApThornLight } from './fighters/ap-thorn-light.js';
import { drawLooseGear } from './fighters/loose-gear.js';
import { drawLeapsBehind } from './scene/cover-crest.js';
import { drawCourtDusk } from './scene/court-dusk.js';
import { drawBridgeBoats } from './scene/bridge-boats.js';
import { drawCoversOver } from './scene/cover-stir.js';
import { drawFighterLight } from './scene/fighter-light.js';
import { onTheSwell } from './scene/gallop/draw-gallop.js';

// a raider leaping from cover rises from behind it, so the cover is drawn again over him, and the
// heroes again over it, as they stand in front of it
function drawRoadAndFighters(painter, { game, view, backdrop, mission, cameraX }) {
  drawCourtDusk(painter, { game, backdrop, mission, cameraX });
  drawApOnStone(painter, { game, backdrop, mission });
  drawApThornLight(painter, { game, sheets: view.lakeSheets });
  drawBridgeBoats(painter, { game, view, cameraX });
  drawFighterLight(painter, { game, backdrop, cameraX });
  drawFloodDrift(painter, { game, sheets: view.fxSheets });
  drawStandingBlocks(painter, { game, sheets: view.fxSheets });
  drawLooseGear(painter, game.effects, view.enemySheets);
  drawLampRims(painter, { game, view });
  drawLeapsBehind(painter, {
    ...{ game, mission, tiles: backdrop?.tiles },
    drawRaider: (fighter) => drawOneFighter(painter, { game, view, fighter, cameraX }),
  });
  drawFighters(painter, { game, view, cameraX });
  drawFlyingBlocks(painter, { game, sheets: view.fxSheets });
  if (drawCoversOver(painter, { game, tiles: backdrop?.tiles, mission })) {
    drawHeroesOver(painter, { game, view, cameraX });
  }
}

// on a ride the heroes are drawn apart, and only the loot the zone keeps goes by with it (`riders`
// false); on a raft at a gallop they ride its swell (sim/gallop/bob.js)
export function drawFightersOnRoad(painter, { riders = true, ...scene }) {
  const { game, view, cameraX } = scene;
  if (!riders) {
    drawLootOnRoad(painter, { game, view, cameraX });

    return;
  }

  onTheSwell(painter, game, () => drawRoadAndFighters(painter, scene));
}

export const drawRidersOnRafts = (painter, scene) =>
  onTheSwell(painter, scene.game, () => drawRiders(painter, scene));
