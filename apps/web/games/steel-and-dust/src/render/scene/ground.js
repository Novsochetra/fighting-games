import { floorBelow, groundAt } from '../../sim/stage/terrain.js';
import { windState } from '../../sim/stage/wind.js';
import { drawnSurface, drawTerrainGround } from './terrain-ground.js';
import { clipInside, clipOutside, zoneGroundStretches } from './zone-grounds.js';
import { drawTileStretches, tileStretches } from '../tiles/tile-stretches.js';
import { daybreakLook } from './daybreak.js';
import { wallHoles } from './falling-blocks.js';

// how long after a raider bursts out of cover the road's beasts keep their heads up
const STARTLED = 150;

const sinceFlush = (game) =>
  Math.min(
    Infinity,
    ...(game?.covers ?? [])
      .filter((cover) => cover.flushed)
      .map((cover) => game.tickCount - cover.flushed.tick),
  );

// what the tiled ground needs of the moment: the halo its lamps glow in, the shade of its depths,
// who stands on its decks, whether the zone's boss is up, whether a raider just burst out of cover
// and the holes fallen bricks left in its walls
function tileLook({ backdrop, tick, colors, game, mission }) {
  return {
    halo: backdrop?.zoneScenes?.halo,
    tick,
    shade: { color: colors.shadow, rim: colors.rim, kits: colors.kitShades },
    fighters: game?.fighters ?? [],
    bossAwake: Boolean(game?.boss) && game.boss.state !== 'ko',
    flushAge: sinceFlush(game),
    startled: sinceFlush(game) < STARTLED,
    sprungAt: (game?.covers ?? []).filter((cover) => cover.leapt).map((cover) => cover.x),
    holes: wallHoles({ game, backdrop, mission }),
    ...weatherLook(game, backdrop),
  };
}

function weatherLook(game, backdrop) {
  return {
    gusting: game ? windState(game).phase === 'gusting' : false,
    daybreak: daybreakLook(game, {
      zoneScenes: backdrop?.zoneScenes,
      dress: backdrop?.tiles?.dress,
    }),
  };
}

function stretchesOf(mission, { zoneGrounds, tiles, cameraX }) {
  if (!mission) {
    return { stretches: [], tiled: [] };
  }

  return {
    stretches: zoneGroundStretches(mission, zoneGrounds, cameraX),
    tiled: tileStretches(mission, tiles, cameraX),
  };
}

// the road follows the terrain's hills and steps, laid from the backdrop's painted cross-section,
// and a zone with a ground of its own laid from its own over its stretch, its steps faced with its
// own rock and its whole strip shown under them; a zone's ground is paving or rock, so no grass
// sways on it
export function drawGround(painter, { cameraX, colors, tick, terrain, backdrop, mission, game }) {
  const surfaceAt = (x) => groundAt(terrain, x);
  const { ground: texture, cliff, deep, zoneGrounds } = backdrop ?? {};
  const road = { cameraX, tick, surfaceAt, cliff, deep };
  const { stretches, tiled } = stretchesOf(mission, {
    zoneGrounds,
    tiles: backdrop?.tiles,
    cameraX,
  });
  if (!stretches.length && !tiled.length) {
    drawTerrainGround(painter, { ...road, colors, texture });

    return;
  }

  const { context } = painter;
  context.save();
  clipOutside(context, stretches, { cameraX, cutouts: tiled });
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
