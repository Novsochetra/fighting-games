import { HER_LIGHT, LURE_HUSH } from '../../art/lure-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { LURE_BELOW } from '../../data/lure.js';
import { clamp } from '../../lib/math.js';
import { luresAbroad } from '../../sim/stage/lure.js';
import { beckonAt } from '../../sim/stage/lure-path.js';
import { floorBelow } from '../../sim/stage/terrain.js';
import { waterRound } from '../../sim/stage/waded-water.js';
import { drawFx } from './ambient/fx-sprite.js';
import { drawFollowers, drawHer } from './lure-body.js';
import { drawGlow } from './lure-stamps.js';

const RAMP = HER_LIGHT.slice(0, 4);
const MARGIN = 70;
// how high over the floor she lights nothing of it any more
const POOL_FROM = 120;

// each of her soft lights: the picture it is drawn from, and how the same is made in code
const HALO = { picture: 'her-halo', width: 84, height: 84, power: 1.5, ramp: RAMP };
const SMALL_HALO = { picture: 'her-halo-small', width: 44, height: 44, power: 1.5, ramp: RAMP };
const POOL = { picture: 'her-pool', width: 86, height: 13, power: 1.2, ramp: RAMP };
// the dusk she brings with her, laid on before any light of hers
const HUSH = {
  name: 'her-hush',
  width: 164,
  height: 128,
  power: 0.7,
  ramp: LURE_HUSH,
  blend: 'source-over',
};
const SMALL_HUSH = { ...HUSH, name: 'her-hush-small', width: 104, height: 80 };
// what she lays on whoever and whatever is near, over them; always made in code
const NEAR = { name: 'her-near', width: 132, height: 104, power: 1.25, ramp: RAMP.slice(0, 3) };

const spritesOf = (backdrop) => backdrop?.zoneScenes?.fx ?? null;

const inView = (x, cameraX) => x > cameraX - MARGIN && x < cameraX + VIEW_WIDTH + MARGIN;

function drawLight(painter, sprites, light, { x, y, alpha }) {
  const image = sprites?.[light.picture]?.image;
  const box = image && {
    x: Math.round(x) - (image.width >> 1),
    y: Math.round(y) - (image.height >> 1),
    alpha: Math.min(1, alpha),
  };

  if (!box || !drawFx(painter, sprites, light.picture, box)) {
    drawGlow(painter, { ...light, name: light.picture, x, y, alpha: alpha * 0.55 });
  }
}

// her light swells and sinks as if it breathed, and calls a little brighter while she waits
export function breathOf({ glow, time, state }) {
  const call = state === 'waiting' ? 0.2 * beckonAt(time) : 0;

  return glow * (0.8 + 0.12 * Math.sin(time / 29) + 0.05 * Math.sin(time / 7) + call);
}

// the row her light falls on: the floor under her, or the water that lies over it
function poolRow(game, { x, y }) {
  const floor = floorBelow(game.terrain, x, y);
  const water = waterRound(game.wading?.spans ?? [], { x, y: floor });

  return water ? water.level + 1 : floor;
}

function drawPool(painter, sprites, { game, lure, breath }) {
  const row = poolRow(game, lure);
  const share = clamp(1 - (row - lure.y) / POOL_FROM, 0, 1);

  drawLight(painter, sprites, POOL, { x: lure.x, y: row + 1, alpha: breath * share });
}

// how much of her shows behind what stands in the zone, or before it: she crosses over from one to the
// other as a light that sinks here and swells there
const sharesIn = (lures, behind) =>
  lures
    .map((lure) => ({ ...lure, glow: lure.glow * (behind ? lure.behind : 1 - lure.behind) }))
    .filter(({ glow }) => glow > 0);

// her light on the road, behind the fighters: its pool on the floor, its halo, she herself and what
// follows her. Drawn a first time under the zone's ground, for a stop that keeps her `behind` it
export function drawLureLight(painter, { game, backdrop, cameraX, behind = false }) {
  const sprites = spritesOf(backdrop);
  const inSight = luresAbroad(game).filter(({ x }) => inView(x, cameraX));
  for (const lure of sharesIn(inSight, behind)) {
    const breath = breathOf(lure);
    drawGlow(painter, { ...HUSH, x: lure.x, y: lure.y, alpha: lure.glow * 0.62 });
    drawPool(painter, sprites, { game, lure, breath });
    drawLight(painter, sprites, HALO, { x: lure.x, y: lure.y, alpha: breath * 0.8 });
    drawHer(painter, sprites, { ...lure, floor: poolRow(game, lure) });
    drawFollowers(painter, sprites, lure);
  }
}

// and faintly on whatever is near her, laid over it
export function drawLureNear(painter, { game, cameraX }) {
  for (const lure of luresAbroad(game).filter(({ x }) => inView(x, cameraX))) {
    drawGlow(painter, { ...NEAR, x: lure.x, y: lure.y + 8, alpha: breathOf(lure) * 0.2 });
  }
}

// where her light is in a bay, never still, and how much of it shows: it kindles by one wall and goes in
// at the other
export function lightBelow({ x, y, to, time, seen }) {
  const shows = Math.min(time / LURE_BELOW.kindle, (to - x) / LURE_BELOW.fade);

  return {
    x: x + 3 * Math.sin(time / 27),
    y: y + 5 * Math.sin(time / 21) + 2 * Math.sin(time / 8),
    alpha: seen ? clamp(shows, 0, 1) : 0,
  };
}

export function drawLuresBelow(painter, { game, backdrop, cameraX }) {
  const sprites = spritesOf(backdrop);
  for (const bay of (game.luresBelow ?? []).filter(({ seen }) => seen)) {
    const light = lightBelow(bay);
    if (light.alpha > 0 && inView(light.x, cameraX)) {
      drawGlow(painter, { ...SMALL_HUSH, ...light, alpha: light.alpha * 0.6 });
      drawLight(painter, sprites, SMALL_HALO, { ...light, alpha: light.alpha * 0.8 });
      drawHer(painter, sprites, {
        ...light,
        heading: bay.heading,
        streams: bay.streams,
        trail: [],
        time: bay.time,
        glow: light.alpha * 0.75,
      });
    }
  }
}
