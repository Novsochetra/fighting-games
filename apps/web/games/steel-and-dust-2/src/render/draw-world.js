import { propsShown } from '../data/missions/props-layout.js';
import { PROP_SPRITES } from '../data/prop-sprites.js';
import { isFightOver } from '../sim/stage/loot-time.js';
import { drawInFront } from './draw-in-front.js';
import { drawOneFighter } from './draw-fighters.js';
import { drawWaterBefore, drawWaterBehind } from './draw-waters.js';
import { drawFightersInStream } from './fighters-in-stream.js';
import { drawRidersOnRafts } from './fighters-on-road.js';
import { drawGroundHazards } from './fx/hazards.js';
import { drawFirstRank } from './fx/krut-hazards.js';
import { shotSurface } from './fx/shot-surface.js';
import { drawRoadCrates } from './road-crates.js';
import { drawBoatLanes } from './scene/boat-lanes.js';
import { drawCoverTells } from './scene/cover-tells.js';
import { drawCoverStir } from './scene/cover-stir.js';
import { drawDeckDevils, drawDevilSkirts } from './scene/deck-devils.js';
import { drawEclipseOnRoad } from './scene/eclipse/draw-on-road.js';
import { drawGallop } from './scene/gallop/draw-gallop.js';
import { drawGround, floorUnderSky } from './scene/ground.js';
import { drawRoadAir } from './scene/road-air.js';
import { drawLandings } from './scene/landings.js';
import { drawLakeLife } from './scene/lake-life.js';
import { drawLakePropsOn } from './scene/lake-props.js';
import { drawLakeWater, drawWakes } from './scene/lake-water.js';
import { drawLureLight, drawLureNear, drawLuresBelow } from './scene/lure-light.js';
import { drawNestTrees } from './scene/nest-trees.js';
import { drawPlatforms } from './scene/platforms.js';
import { drawPools } from './scene/pool-water.js';
import { drawOverheadProps, drawRoadProps } from './scene/road-props.js';
import { drawSwingBlocks } from './scene/swing-blocks.js';
import { drawTrees } from './scene/trees.js';
import { drawWadeWater } from './scene/wade-water.js';
import { waterSceneOf } from './scene/water-scene.js';
import { drawPickups } from './scene/pickups.js';
import { drawProps } from './scene/props/index.js';
import { scenePalette } from './scene/scene-palette.js';
import { missionOf } from '../sim/stage/mission.js';
import { isPitchDark } from './fighters/world-dims.js';
import { drawExits } from './ride/exits.js';
import { drawZoneLights } from './lights/zone-lights.js';
import { drawLooseStones } from './scene/loose-stones.js';
import { drawWingShadow } from './scene/wing-shadow.js';
import { drawOnWalls } from './wall/on-walls.js';

// a drop spot's shadow falls on whatever is under the open sky in each column: a deck, or the turf
function drawHazardsOnRoad(painter, { game, view, backdrop, cameraX }) {
  const floorAt = floorUnderSky(game.terrain, backdrop);
  drawFirstRank(painter, { game, floorAt }, view.fxSheets);
  drawGroundHazards(painter, game.projectiles, view.fxSheets, {
    floorAt,
    surfaceAt: shotSurface(game.terrain, missionOf(game)),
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
  const { boats } = game;
  drawLandings(painter, { landings, cameraX, sheets: view.lakeSheets, tick, halo, boats });
  const opened = PROP_SPRITES[mission.endWall]?.opensWithBoss && isFightOver(game);
  const props = propsShown(mission, game.wallSmashed || Boolean(opened));
  drawProps(painter, { game, cameraX, props, sheets: view.propSheets });
  drawTrees(painter, view.fxSheets, { trees: game.trees, cameraX });
  drawNestTrees(painter, view.fxSheets, { nests: game.nests, backdrop, cameraX });
  drawPlatforms(painter, { cameraX, terrain: game.terrain, sheets: view.platformSheets });
  drawCoverStir(painter, { game, tiles: backdrop?.tiles, mission });
  drawCoverTells(painter, { game, tiles: backdrop?.tiles, mission });
  const { shallows, theme } = mission;
  const ripples = Boolean(backdrop?.poolRipples);
  drawPools(painter, { water: game.terrain.water, shallows, theme, cameraX, tick, ripples });
  drawExits(painter, { game, mission, backdrop, cameraX });
  drawGallop(painter, { game, view, backdrop, cameraX }, 'behind');
  drawLakeLife(painter, { game, sheets: view.lakeSheets, cameraX });
  drawWakes(painter, { game, sheets: view.lakeSheets, cameraX });
  drawDeckDevils(painter, { game, sheets: view.fxSheets });
  drawBoatLanes(painter, {
    game,
    cameraX,
    boatSheets: view.boatSheets,
    lakeSheets: view.lakeSheets,
    fxSheets: view.fxSheets,
    landings,
    halo,
    drawRider: (fighter) => drawOneFighter(painter, { game, view, fighter, cameraX }),
    drawRiders: () => drawRidersOnRafts(painter, { game, view, cameraX }),
  });
  drawDevilSkirts(painter, { game, sheets: view.fxSheets });
  drawLakeWater(painter, { game, sheets: view.lakeSheets, cameraX });
  drawLakePropsOn('road', painter, { game, view, backdrop, cameraX });
}

// on a ride the heroes are drawn apart, riding between the zones (`riders` false)
export function drawWorld(painter, { game, view, cameraX, setLayer, riders = true }) {
  const mission = missionOf(game);
  const palette = scenePalette(mission.theme);
  const backdrop = view.backdrops[mission.theme];
  const { terrain, tickCount: tick } = game;
  const waterScene = waterSceneOf({ terrain, backdrop, palette, cameraX, tick });
  const flooded = { game, view, art: backdrop?.flood, backdrop, mission, cameraX };

  drawWaterBehind(painter, { game, view, palette, waterScene, flooded, riders });
  drawLureLight(painter, { game, backdrop, cameraX, behind: true });
  drawGround(painter, { cameraX, colors: palette.ground, tick, terrain, backdrop, mission, game });
  drawOnWalls(painter, flooded);

  const air = { game, backdrop, mission, cameraX };
  drawRoadAir(painter, air, 'road');
  drawEclipseOnRoad(painter, air);
  drawLuresBelow(painter, { game, backdrop, cameraX });
  drawStanding(painter, { game, view, mission, backdrop, cameraX });
  drawRoadAir(painter, air, 'along');
  drawZoneLights(painter, { game, mission, cameraX, pieces: backdrop?.tiles?.dress });
  drawRoadAir(painter, air, 'wall');
  drawLakePropsOn('light', painter, { game, view, backdrop, cameraX });
  drawLooseStones(painter, { game, backdrop, mission, cameraX });
  drawRoadCrates(painter, { game, view, mission, backdrop, cameraX });
  drawSwingBlocks(painter, { game, backdrop, cameraX });
  drawRoadProps(painter, { game, view, backdrop, cameraX });
  drawPickups(painter, game.pickups);
  drawHazardsOnRoad(painter, { game, view, backdrop, cameraX });
  drawLureLight(painter, { game, backdrop, cameraX });
  drawRoadAir(painter, { ...air, riding: !riders }, 'behind');
  if (!isPitchDark(game)) {
    // over all there is, but not over who has to be seen
    drawWingShadow(painter, { game, backdrop, cameraX });
  }

  drawFightersInStream(painter, { game, view, backdrop, mission, cameraX, riders });
  drawWadeWater(painter, { game, backdrop, cameraX });
  drawLureNear(painter, { game, cameraX });
  if (!isPitchDark(game)) {
    drawWaterBefore(painter, { view, waterScene, flooded });
  }

  drawOverheadProps(painter, { game, view, backdrop, cameraX });
  drawInFront(painter, { game, view, riders, cameraX, setLayer });
}
