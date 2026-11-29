import { propsShown } from '../data/missions/props-layout.js';
import { drawFighters } from './draw-fighters.js';
import { drawDebugBoxes } from './fx/debug-boxes.js';
import { drawEffects } from './fx/effects.js';
import { drawFloaters } from './fx/floaters.js';
import { drawGroundHazards, drawProjectiles, drawShockwaves } from './fx/hazards.js';
import { drawParticles } from './fx/particles.js';
import { drawSummons } from './fx/summons.js';
import { drawCrates } from './scene/crate.js';
import { drawGround, floorUnderSky } from './scene/ground.js';
import { drawMoats } from './scene/moats.js';
import { drawNestTrees } from './scene/nest-trees.js';
import { drawPlatforms } from './scene/platforms.js';
import { drawOverheadProps, drawRoadProps } from './scene/road-props.js';
import { drawTrees } from './scene/trees.js';
import { drawLootSparkles } from './scene/loot.js';
import { drawPickups } from './scene/pickups.js';
import { drawProps } from './scene/props/index.js';
import { scenePalette } from './scene/scene-palette.js';
import { missionOf } from '../sim/stage/mission.js';
import { drawPlayerTags } from './fighters/player-tags.js';

// a drop spot's shadow falls on whatever is under the open sky in each column: a deck, or the turf
function drawHazardsOnRoad(painter, { game, view, backdrop, cameraX }) {
  drawGroundHazards(painter, game.projectiles, view.fxSheets, {
    floorAt: floorUnderSky(game.terrain, backdrop),
    enemySheets: view.enemySheets,
    backdrop,
    cameraX,
    heroX: game.player.x,
  });
}

export function drawWorld(painter, { game, view, cameraX }) {
  const mission = missionOf(game);
  const palette = scenePalette(mission.theme);
  const colors = palette.ground;
  const backdrop = view.backdrops[mission.theme];
  const { terrain, tickCount: tick } = game;
  // the water lies behind the road, so each bank's rock face stands over its edge and runs on
  // down into it
  drawMoats(painter, {
    water: terrain.water,
    cameraX,
    tick,
    glints: palette.ambient.glints,
    summons: game.summons,
    sheets: view.fxSheets,
  });
  drawGround(painter, { cameraX, colors, tick, terrain, backdrop });
  const props = propsShown(mission, game.wallSmashed);
  drawProps(painter, { cameraX, props, sheets: view.propSheets });
  drawTrees(painter, view.fxSheets, { trees: game.trees, cameraX });
  drawNestTrees(painter, view.fxSheets, { nests: game.nests, backdrop, cameraX });
  drawPlatforms(painter, { cameraX, terrain: game.terrain, sheets: view.platformSheets });
  drawCrates(painter, game.crates, cameraX);
  drawRoadProps(painter, { game, view, cameraX });
  drawPickups(painter, game.pickups);
  drawHazardsOnRoad(painter, { game, view, backdrop, cameraX });
  drawFighters(painter, { game, view, cameraX });
  drawOverheadProps(painter, { game, view, cameraX });
  drawSummons(painter, game.summons, view.fxSheets);
  drawShockwaves(painter, game.shockwaves);
  drawProjectiles(painter, game.projectiles, view.fxSheets);
  drawParticles(painter, game.particles);
  drawEffects(painter, game.effects);
  drawLootSparkles(painter, { game, sheets: view.lootSheets });
  drawFloaters(painter, game.floaters);
  drawPlayerTags(painter, game);
  if (game.settings.hitboxes) {
    drawDebugBoxes(painter, game);
  }
}
