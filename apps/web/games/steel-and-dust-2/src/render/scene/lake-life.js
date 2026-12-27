import { VIEW_WIDTH } from '../../config.js';
import { LAKE } from '../../data/boats.js';
import { LAKE_LIFE } from '../../data/lake-life.js';
import { washNamed } from '../../data/lake-washes.js';
import { clamp } from '../../lib/math.js';
import { fishLeapX } from '../../sim/hazards/fish-leaps.js';
import { trait } from './ambient/motion.js';
import { drawLakeFrame } from './lake-sprites.js';

const FLOCK_SALT = 5100;
const FISH_FRAMES = 4;

const isWet = (span) => Boolean(span.lake && !span.dry);

const lakeOnScreen = (water, cameraX) =>
  water.some((span) => isWet(span) && span.to > cameraX && span.from < cameraX + VIEW_WIDTH);

function drawFlock(context, sheets, { tick, cameraX, wash }) {
  const period = Math.floor(tick / LAKE_LIFE.flockEvery);
  const age = tick - period * LAKE_LIFE.flockEvery;
  const [top, bottom] = wash.flockY ?? LAKE_LIFE.flockY;
  const lead = VIEW_WIDTH + 20 - age * LAKE_LIFE.flockSpeed;
  const height = top + trait(period + FLOCK_SALT, 0) * (bottom - top);

  const [behind, higher] = wash.flockStep ?? LAKE_LIFE.flockStep;
  for (let i = 0; i < LAKE_LIFE.flockSize; i++) {
    const x = cameraX + lead + i * behind;
    const y = height - i * higher;
    const frame = Math.floor(age / LAKE_LIFE.flapTicks + i * 1.5) % 4;
    drawLakeFrame(context, sheets, { name: wash.egret, frame, x, y });
  }
}

function drawLeap(context, sheets, { game, tick, name }) {
  const leap = game.fishLeap;
  const period = Math.floor(tick / LAKE_LIFE.leapEvery);
  const frame = Math.floor((tick - period * LAKE_LIFE.leapEvery) / LAKE_LIFE.leapTicks);
  if (!leap?.open || leap.period !== period || frame >= FISH_FRAMES) {
    return;
  }

  const x = fishLeapX(game, leap);
  drawLakeFrame(context, sheets, {
    name,
    frame,
    x,
    y: LAKE.surface + 6,
    facing: leap.facing,
  });
}

function drawFadedFlock(context, sheets, { share, ...where }) {
  if (share === 1) {
    drawFlock(context, sheets, where);
    return;
  }

  context.globalAlpha = share;
  drawFlock(context, sheets, where);
  context.globalAlpha = 1;
}

// the egrets of a road that goes on to other places keep to its lake (`egrets`, how far past it they
// are still seen), thinning out as it falls behind; a lake whose scene flies its own has none
// (`egrets: false`)
function flockShare({ from, to, egrets }, cameraX) {
  if (egrets === false) {
    return 0;
  }

  const past = Math.max(from - cameraX - VIEW_WIDTH, cameraX - to, 0);

  return egrets === undefined || past === 0 ? 1 : clamp(1 - past / egrets, 0, 1);
}

// the egrets cross the sky over the whole stage, the piers and the pool too, or they would blink
// out mid-flight as the lake's last stretch leaves the screen
export function drawLakeLife(painter, { game, sheets, cameraX }) {
  const water = game.terrain.water ?? [];
  const lake = water.find(isWet);
  if (!lake) {
    return;
  }

  const wash = washNamed(lake.wash);
  const tick = game.tickCount;
  if (wash.fish && lakeOnScreen(water, cameraX)) {
    drawLeap(painter.context, sheets, { game, tick, name: wash.fish });
  }

  const share = flockShare(lake, cameraX);
  if (share > 0) {
    drawFadedFlock(painter.context, sheets, { tick, cameraX, share, wash });
  }
}
