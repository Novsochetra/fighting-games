import { VIEW_WIDTH } from '../../config.js';
import { LAKE } from '../../data/boats.js';
import { LAKE_LIFE } from '../../data/lake-life.js';
import { fishLeapX } from '../../sim/hazards/fish-leaps.js';
import { trait } from './ambient/motion.js';
import { drawLakeFrame } from './lake-sprites.js';

const FLOCK_SALT = 5100;
const FISH_FRAMES = 4;

const lakeOnScreen = (water, cameraX) =>
  water.some((span) => span.lake && span.to > cameraX && span.from < cameraX + VIEW_WIDTH);

function drawFlock(context, sheets, { tick, cameraX }) {
  const period = Math.floor(tick / LAKE_LIFE.flockEvery);
  const age = tick - period * LAKE_LIFE.flockEvery;
  const [top, bottom] = LAKE_LIFE.flockY;
  const lead = VIEW_WIDTH + 20 - age * LAKE_LIFE.flockSpeed;
  const height = top + trait(period + FLOCK_SALT, 0) * (bottom - top);

  for (let i = 0; i < LAKE_LIFE.flockSize; i++) {
    const x = cameraX + lead + i * 18;
    const y = height - i * 6;
    const frame = Math.floor(age / LAKE_LIFE.flapTicks + i * 1.5) % 4;
    drawLakeFrame(context, sheets, { name: 'egret', frame, x, y });
  }
}

function drawLeap(context, sheets, { game, tick }) {
  const leap = game.fishLeap;
  const period = Math.floor(tick / LAKE_LIFE.leapEvery);
  const frame = Math.floor((tick - period * LAKE_LIFE.leapEvery) / LAKE_LIFE.leapTicks);
  if (!leap?.open || leap.period !== period || frame >= FISH_FRAMES) {
    return;
  }

  const x = fishLeapX(game, leap);
  drawLakeFrame(context, sheets, {
    name: 'fish',
    frame,
    x,
    y: LAKE.surface + 6,
    facing: leap.facing,
  });
}

// the egrets cross the sky over the whole stage, the piers and the pool too, or they would blink
// out mid-flight as the lake's last stretch leaves the screen
export function drawLakeLife(painter, { game, sheets, cameraX }) {
  const water = game.terrain.water ?? [];
  if (!water.some((span) => span.lake)) {
    return;
  }

  const tick = game.tickCount;
  if (lakeOnScreen(water, cameraX)) {
    drawLeap(painter.context, sheets, { game, tick });
  }

  drawFlock(painter.context, sheets, { tick, cameraX });
}
