import { VIEW_WIDTH } from '../../../config.js';
import { hashInt } from '../../../lib/math.js';
import { BAT_SHAPES } from './bat-shapes.js';
import { isOnScreen, trait } from './motion.js';
import { drawPaintedAnimal } from './painted-animal.js';

const SALT = 19000;
const CROSS_TICKS = 640;
const BAT_WIDTH = 7;
const BEAT_TICKS = 4;
const SPREAD = 40;
const TRAVEL = VIEW_WIDTH + SPREAD + BAT_WIDTH * 2;

function drawBat(painter, { x, y, beats }, { effect }) {
  const shape = BAT_SHAPES[effect.look ?? 'small'];
  if (!isOnScreen(x, y, shape.width)) {
    return;
  }

  const left = Math.round(x);
  const top = Math.round(y);
  const pose = shape.poses[shape.beat[beats % shape.beat.length]];
  for (const [offsetX, offsetY, width, height] of pose) {
    painter.rect(left + offsetX, top + offsetY, width, height);
  }
}

function drawPaintedBat(painter, { x, y, beats, heading }, { effect, sprites }) {
  const name = effect.frames[beats % effect.frames.length];
  drawPaintedAnimal(painter, sprites, name, { x, y, flip: heading < 0 });
}

function colonyOf(crossing) {
  const seed = crossing + SALT;

  return {
    seed,
    size: 2 + (hashInt(seed) % 3),
    heading: hashInt(seed + 1) % 2 ? 1 : -1,
    lift: Math.round(trait(seed, 1) * 24) - 12,
  };
}

// bats never fly straight: each one darts back and forth and bobs on its own beat; `apart` keeps so many columns more
// between one and the next
function batAt(colony, { i, progress, tick, apart }) {
  const seed = colony.seed * 7 + i;
  const along = progress * TRAVEL - BAT_WIDTH - trait(seed, 2) * SPREAD - i * apart;
  const dart = Math.sin(tick * (0.05 + trait(seed, 3) * 0.04) + i * 2.1) * 10;
  const x = colony.heading > 0 ? along + dart : VIEW_WIDTH - along + dart;
  const bob = Math.sin(tick * 0.13 + i * 1.3) * 3 + Math.sin(tick * 0.031 + i) * 7;

  return {
    x,
    y: colony.lift + i * 5 + bob,
    beats: Math.floor((tick + i * 2) / BEAT_TICKS),
    heading: colony.heading,
  };
}

export function drawBats(painter, { effect, tick, colors, sprites }) {
  const crossTicks = Math.min(effect.period, CROSS_TICKS);
  const crossing = Math.floor(tick / effect.period);
  const elapsed = tick - crossing * effect.period;
  if (elapsed >= crossTicks) {
    return;
  }

  const { apart = 0 } = effect;
  const colony = colonyOf(crossing);
  const draw = effect.frames ? drawPaintedBat : drawBat;
  painter.use(colors.bat);
  for (let i = 0; i < colony.size; i++) {
    const bat = batAt(colony, { i, progress: elapsed / crossTicks, tick, apart });
    draw(painter, { ...bat, y: effect.y + bat.y }, { effect, sprites });
  }
}
