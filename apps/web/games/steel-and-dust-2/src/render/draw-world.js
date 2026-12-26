import { propsShown } from '../data/missions/props-layout.js';
import { PROP_SPRITES } from '../data/prop-sprites.js';
import { isFightOver } from '../sim/stage/loot-time.js';
import { drawOneFighter } from './draw-fighters.js';
import { drawWaterBefore, drawWaterBehind } from './draw-waters.js';
import { drawFightersOnRoad, drawRidersOnRafts } from './fighters-on-road.js';
import { drawRoadCrates } from './road-crates.js';
import { drawDebugBoxes } from './fx/debug-boxes.js';
import { drawEffects } from './fx/effects.js';
import { drawFloaters } from './fx/floaters.js';
import { drawGroundHazards, drawProjectiles, drawShockwaves } from './fx/hazards.js';
import { drawParticles } from './fx/particles.js';
import { shotSurface } from './fx/shot-surface.js';
import { drawSummons } from './fx/summons.js';
import { drawBoatLanes } from './scene/boat-lanes.js';
import { drawCoverTells } from './scene/cover-tells.js';
import { drawCoverStir } from './scene/cover-stir.js';
import { drawFloodOnWalls } from './scene/clear-water/draw-water.js';
import { drawGallop } from './scene/gallop/draw-gallop.js';
import { drawGround, floorUnderSky } from './scene/ground.js';
import { drawRoadAir } from './scene/road-air.js';
import { drawLandings } from './scene/landings.js';
import { drawLakeLife } from './scene/lake-life.js';
import { drawLakePropsOn } from './scene/lake-props.js';
import { drawLakeWater, drawWakes } from './scene/lake-water.js';
import { drawLakeRaid } from './fx/lake-raid.js';
import { drawLureLight, drawLureNear, drawLuresBelow } from './scene/lure-light.js';
import { drawNestTrees } from './scene/nest-trees.js';
import { drawPlatforms } from './scene/platforms.js';
import { drawPools } from './scene/pool-water.js';
import { drawOverheadProps, drawRoadProps } from './scene/road-props.js';
import { drawTrees } from './scene/trees.js';
import { drawWadeWater } from './scene/wade-water.js';
import { waterSceneOf } from './scene/water-scene.js';
import { drawLootSparkles } from './scene/loot.js';
import { drawPickups } from './scene/pickups.js';
import { drawProps } from './scene/props/index.js';
import { scenePalette } from './scene/scene-palette.js';
import { missionOf } from '../sim/stage/mission.js';
import { drawPlayerTags } from './fighters/player-tags.js';
import { isPitchDark } from './fighters/world-dims.js';
import { drawExits } from './ride/exits.js';
import { drawZoneLights } from './lights/zone-lights.js';
import { drawCrumbles } from './scene/crumbles.js';
import { drawFallingBlocks } from './scene/falling-blocks.js';
import { drawTimberProps } from './scene/timber-props.js';

// a drop spot's shadow falls on whatever is under the open sky in each column: a deck, or the turf
function drawHazardsOnRoad(painter, { game, view, backdrop, cameraX }) {
  drawGroundHazards(painter, game.projectiles, view.fxSheets, {
    floorAt: floorUnderSky(game.terrain, backdrop),
    enemySheets: view.enemySheets,
    backdrop,
    cameraX,
    heroX: game.player.x,
    fences: game.fences,
  });
}

function drawStanding(painter, { game, view, mission, backdrop, cameraX }) {
  const tick = game.tickCount;
  const halo = backdrop?.zoneScenes?.halo;
  const { landings } = mission;
  drawLandings(painter, { landings, cameraX, sheets: view.lakeSheets, tick, halo });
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
  drawGallop(painter, { game, view, backdrop, cameraX }, 'behind');
  drawLakeLife(painter, { game, sheets: view.lakeSheets, cameraX });
  drawWakes(painter, { game, sheets: view.lakeSheets, cameraX });
  drawBoatLanes(painter, {
    game,
    cameraX,
    boatSheets: view.boatSheets,
    lakeSheets: view.lakeSheets,
    landings,
    halo,
    drawRider: (fighter) => drawOneFighter(painter, { game, view, fighter, cameraX }),
    drawRiders: () => drawRidersOnRafts(painter, { game, view, cameraX }),
  });
  drawLakeWater(painter, { game, sheets: view.lakeSheets, cameraX });
  drawLakePropsOn('road', painter, { game, view, backdrop, cameraX });
}

export function drawInFront(painter, { game, view, riders }) {
  drawLakeRaid(painter, { game, sheets: view.lakeSheets });
  drawSummons(painter, game.summons, view.fxSheets);
  drawShockwaves(painter, game.shockwaves, view.fxSheets);
  const backdrop = view.backdrops?.[missionOf(game).theme];
  const surfaceAt = shotSurface(game.terrain);
  drawProjectiles(painter, game.projectiles, view.fxSheets, { backdrop, surfaceAt });
  drawParticles(painter, game.particles);
  drawEffects(painter, game.effects);
  drawLootSparkles(painter, { game, sheets: view.lootSheets });
  drawFloaters(painter, game.floaters, {
    edged: game.boss?.def.edgedText,
    all: missionOf(game).edgedWords,
  });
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
  const waterScene = waterSceneOf({ terrain, backdrop, palette, cameraX, tick });
  const flooded = { game, view, art: backdrop?.flood, backdrop, mission, cameraX };

  drawWaterBehind(painter, { game, view, palette, waterScene, flooded, riders });
  drawLureLight(painter, { game, backdrop, cameraX, behind: true });
  drawGround(painter, { cameraX, colors: palette.ground, tick, terrain, backdrop, mission, game });
  drawFloodOnWalls(painter, flooded);

  const air = { game, backdrop, mission, cameraX };
  drawRoadAir(painter, air, 'road');
  drawLuresBelow(painter, { game, backdrop, cameraX });
  drawStanding(painter, { game, view, mission, backdrop, cameraX });
  drawZoneLights(painter, { game, mission, cameraX, pieces: backdrop?.tiles?.dress });
  drawLakePropsOn('light', painter, { game, view, backdrop, cameraX });
  drawTimberProps(painter, { game, backdrop, mission, cameraX });
  drawCrumbles(painter, { game, mission, cameraX });
  drawFallingBlocks(painter, { game, backdrop, mission, cameraX });
  drawRoadCrates(painter, { game, view, mission, backdrop, cameraX });
  drawRoadProps(painter, { game, view, backdrop, cameraX });
  drawPickups(painter, game.pickups);
  drawHazardsOnRoad(painter, { game, view, backdrop, cameraX });
  drawLureLight(painter, { game, backdrop, cameraX });
  drawRoadAir(painter, { ...air, riding: !riders }, 'behind');
  drawFightersOnRoad(painter, { game, view, backdrop, mission, cameraX, riders });
  drawWadeWater(painter, { game, backdrop, cameraX });
  drawLureNear(painter, { game, cameraX });
  if (!isPitchDark(game)) {
    drawWaterBefore(painter, { view, waterScene, flooded });
  }

  drawOverheadProps(painter, { game, view, backdrop, cameraX });
  drawInFront(painter, { game, view, riders });
}
