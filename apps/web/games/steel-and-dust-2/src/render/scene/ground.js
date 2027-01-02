import { floorBelow, groundAt } from '../../sim/stage/terrain.js';
import { flamesLean } from '../../sim/hazards/bat-stream.js';
import { windState } from '../../sim/stage/wind.js';
import { drawnSurface, drawTerrainGround } from './terrain-ground.js';
import {
  clipInside,
  clipOutside,
  coversView,
  insideEdges,
  zoneGroundStretches,
} from './zone-grounds.js';
import { sheetsLap } from '../tiles/sheet-lap.js';
import { burnsFor } from './eclipse/passed-lamps.js';
import { groundShade } from '../tiles/stretch-shading.js';
import { drawTileStretches, roadStretches, tileStretches } from '../tiles/tile-stretches.js';
import { turnShare } from './boss-turn.js';
import { wallHoles } from './falling-blocks.js';
import { fallsOf, sinceFall } from './last-fall.js';

// how long after a raider bursts out of cover, or a tower comes down, the road's beasts keep their
// heads up
const STARTLED = 150;

const sinceFlush = (game) =>
  Math.min(
    sinceFall(game),
    ...(game?.covers ?? [])
      .filter((cover) => cover.flushed)
      .map((cover) => game.tickCount - cover.flushed.tick),
  );

// what the tiled ground needs of the moment: the halo its lamps glow in, the shade of its depths,
// who stands on its decks, whether the zone's boss is up, whether a raider just burst out of cover,
// the holes fallen bricks left in its walls and the towers coming down on it
function tileLook({ backdrop, tick, colors, game, mission }) {
  return {
    halo: backdrop?.zoneScenes?.halo,
    tick,
    shade: groundShade(colors),
    fighters: game?.fighters ?? [],
    fences: game?.fences,
    bossAwake: Boolean(game?.boss) && game.boss.state !== 'ko',
    flushAge: sinceFlush(game),
    startled: sinceFlush(game) < STARTLED,
    sprungAt: (game?.covers ?? []).filter((cover) => cover.leapt).map((cover) => cover.x),
    holes: wallHoles({ game, backdrop, mission }),
    laps: sheetsLap(game, mission),
    falls: fallsOf(game),
    ...weatherLook(game),
  };
}

function weatherLook(game) {
  return {
    burns: game && burnsFor(game),
    gusting: game ? windState(game).phase === 'gusting' || flamesLean(game) : false,
    turned: turnShare(game) > 0,
  };
}

// the screen rests at a zone's wall, and where the next zone's scene begins right there its tiles, just out of
// view, cover the road as well
const beginsAtAWall = ({ zone }) => zone.sceneFrom !== undefined;

function stretchesOf(mission, { zoneGrounds, tiles, cameraX }) {
  if (!mission) {
    return { stretches: [], tiled: [], atTheWall: [] };
  }

  return {
    stretches: zoneGroundStretches(mission, zoneGrounds, cameraX),
    tiled: tileStretches(mission, tiles, cameraX),
    atTheWall: roadStretches(mission, tiles).filter(beginsAtAWall),
  };
}

function drawRoadBetween(painter, { grounds, road, colors, texture }) {
  const { stretches, tiled, atTheWall } = grounds;
  if (coversView([...stretches.map(insideEdges), ...tiled, ...atTheWall], road.cameraX)) {
    return;
  }

  const { context } = painter;
  context.save();
  clipOutside(context, stretches, { cameraX: road.cameraX, cutouts: tiled });
  drawTerrainGround(painter, { ...road, colors, texture });
  context.restore();
}

// the road follows the terrain's hills and steps, laid from the backdrop's painted cross-section,
// and a zone with a ground of its own laid from its own over its stretch, its steps faced with its
// own rock and its whole strip shown under them; a zone's ground is paving or rock, so no grass
// sways on it
export function drawGround(painter, { cameraX, colors, tick, terrain, backdrop, mission, game }) {
  const surfaceAt = (x) => groundAt(terrain, x);
  const { ground: texture, cliff, deep, zoneGrounds } = backdrop ?? {};
  const road = { cameraX, tick, surfaceAt, cliff, deep };
  const grounds = stretchesOf(mission, { zoneGrounds, tiles: backdrop?.tiles, cameraX });
  const { stretches, tiled } = grounds;
  if (!stretches.length && !tiled.length) {
    drawTerrainGround(painter, { ...road, colors, texture });

    return;
  }

  drawRoadBetween(painter, { grounds, road, colors, texture });

  const { context } = painter;
  for (const stretch of stretches) {
    context.save();
    clipInside(context, stretch, cameraX);
    drawTerrainGround(painter, {
      ...road,
      colors: { ...colors, grass: null },
      texture: stretch.texture,
      cliff: stretch.texture.cliff,
      deep: null,
    });
    context.restore();
  }

  const look = tileLook({ backdrop, tick, colors, game, mission });
  drawTileStretches(painter, { stretches: tiled, terrain, tiles: backdrop?.tiles, cameraX, look });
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
