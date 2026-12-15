import { propsShown } from '../data/missions/props-layout.js';
import { PROP_SPRITES } from '../data/prop-sprites.js';
import { isFightOver } from '../sim/stage/loot-time.js';
import { drawFightersOnRoad } from './fighters-on-road.js';
import { drawDebugBoxes } from './fx/debug-boxes.js';
import { drawEffects } from './fx/effects.js';
import { drawFloaters } from './fx/floaters.js';
import { drawGroundHazards, drawProjectiles, drawShockwaves } from './fx/hazards.js';
import { drawParticles } from './fx/particles.js';
import { drawSummons } from './fx/summons.js';
import { drawBoatLanes } from './scene/boat-lanes.js';
import { drawCoverTells } from './scene/cover-tells.js';
import { drawCoverStir } from './scene/cover-stir.js';
import { drawCrates } from './scene/crate.js';
import { drawGround, floorUnderSky } from './scene/ground.js';
import { drawLake, drawLakeFront } from './scene/lake.js';
import { drawLandings } from './scene/landings.js';
import { drawLakeLife } from './scene/lake-life.js';
import { drawLakeProps } from './scene/lake-props.js';
import { drawLakeWater, drawWakes } from './scene/lake-water.js';
import { drawLakeRaid } from './fx/lake-raid.js';
import { drawMoats } from './scene/moats.js';
import { drawNestTrees } from './scene/nest-trees.js';
import { drawPlatforms } from './scene/platforms.js';
import { drawPools } from './scene/pool-water.js';
import { drawOverheadProps, drawRoadProps } from './scene/road-props.js';
import { drawTrees } from './scene/trees.js';
import { drawLootSparkles } from './scene/loot.js';
import { drawPickups } from './scene/pickups.js';
import { drawProps } from './scene/props/index.js';
import { scenePalette } from './scene/scene-palette.js';
import { missionOf } from '../sim/stage/mission.js';
import { drawPlayerTags } from './fighters/player-tags.js';
import { drawExits } from './ride/exits.js';
import { drawZoneLights } from './lights/zone-lights.js';
import { drawCrumbles } from './scene/crumbles.js';
import { drawFallingBlocks, drawTimberProps } from './scene/falling-blocks.js';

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

// the lake behind the boats, then the water a moat shows: the water lies behind the road, so each
// bank's rock face stands over its edge and runs on down into it
function drawWater(painter, { game, view, palette, waterScene }) {
  drawLake(painter, waterScene);
  drawMoats(painter, {
    water: waterScene.water,
    cameraX: waterScene.cameraX,
    tick: waterScene.tick,
    glints: palette.ambient.glints,
    gully: waterScene.gully,
    summons: game.summons,
    sheets: view.fxSheets,
  });
}

function drawStanding(painter, { game, view, mission, backdrop, cameraX }) {
  const tick = game.tickCount;
  drawLandings(painter, {
    landings: mission.landings,
    cameraX,
    sheets: view.lakeSheets,
    tick,
    halo: backdrop?.zoneScenes?.halo,
  });
  const opened = PROP_SPRITES[mission.endWall]?.opensWithBoss && isFightOver(game);
  const props = propsShown(mission, game.wallSmashed || Boolean(opened));
  drawProps(painter, { cameraX, props, sheets: view.propSheets });
  drawTrees(painter, view.fxSheets, { trees: game.trees, cameraX });
  drawNestTrees(painter, view.fxSheets, { nests: game.nests, backdrop, cameraX });
  drawPlatforms(painter, { cameraX, terrain: game.terrain, sheets: view.platformSheets });
  drawCoverStir(painter, { game, tiles: backdrop?.tiles, mission });
  drawCoverTells(painter, { game, tiles: backdrop?.tiles });
  const { shallows, theme } = mission;
  const ripples = Boolean(backdrop?.poolRipples);
  drawPools(painter, { water: game.terrain.water, shallows, theme, cameraX, tick, ripples });
  drawExits(painter, { game, mission, backdrop, cameraX });
  drawLakeLife(painter, { game, sheets: view.lakeSheets, cameraX });
  drawWakes(painter, { game, sheets: view.lakeSheets, cameraX });
  drawBoatLanes(painter, {
    game,
    cameraX,
    boatSheets: view.boatSheets,
    lakeSheets: view.lakeSheets,
  });
  drawLakeWater(painter, { game, sheets: view.lakeSheets, cameraX });
  drawLakeProps(painter, { game, sheets: view.lakeSheets, cameraX });
}

function drawInFront(painter, { game, view, riders }) {
  drawLakeRaid(painter, { game, sheets: view.lakeSheets });
  drawSummons(painter, game.summons, view.fxSheets);
  drawShockwaves(painter, game.shockwaves);
  drawProjectiles(painter, game.projectiles, view.fxSheets);
  drawParticles(painter, game.particles);
  drawEffects(painter, game.effects);
  drawLootSparkles(painter, { game, sheets: view.lootSheets });
  drawFloaters(painter, game.floaters);
  if (riders) {
    drawPlayerTags(painter, game);
  }

  if (game.settings.hitboxes) {
    drawDebugBoxes(painter, game);
  }
}

// on a ride the heroes are drawn apart, riding between the zones (`riders` false)
export function drawWorld(painter, { game, view, cameraX, riders = true }) {
  const mission = missionOf(game);
  const palette = scenePalette(mission.theme);
  const backdrop = view.backdrops[mission.theme];
  const { terrain, tickCount: tick } = game;
  const waterScene = {
    water: terrain.water,
    lake: backdrop?.lake,
    gully:
      backdrop?.moat === 'gully'
        ? {
            colors: palette.gully,
            ground: backdrop.ground,
            deep: backdrop.deep,
            cliff: backdrop.cliff,
            picture: backdrop.gully,
          }
        : null,
    cameraX,
    tick,
  };

  drawWater(painter, { game, view, palette, waterScene });
  drawGround(painter, { cameraX, colors: palette.ground, tick, terrain, backdrop, mission, game });
  drawStanding(painter, { game, view, mission, backdrop, cameraX });
  drawZoneLights(painter, { game, mission, cameraX, pieces: backdrop?.tiles?.dress });
  drawTimberProps(painter, { game, backdrop, mission, cameraX });
  drawCrumbles(painter, { game, mission, cameraX });
  drawFallingBlocks(painter, { game, backdrop, mission, cameraX });
  drawCrates(painter, game.crates, cameraX);
  drawRoadProps(painter, { game, view, cameraX });
  drawPickups(painter, game.pickups);
  drawHazardsOnRoad(painter, { game, view, backdrop, cameraX });
  if (riders) {
    drawFightersOnRoad(painter, { game, view, backdrop, mission, cameraX });
  }

  drawLakeFront(painter, waterScene);
  drawOverheadProps(painter, { game, view, cameraX });
  drawInFront(painter, { game, view, riders });
}
