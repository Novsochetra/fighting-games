import { VIEW_WIDTH } from '../../../config.js';
import { hashInt } from '../../../lib/math.js';
import { isOnScreen, trait, twoFrame } from './motion.js';
import { drawPaintedAnimal } from './painted-animal.js';
import { playingFrame } from './playing-frame.js';

const SALT = 4100;
const CROSS_TICKS = 720;
const BIRD_WIDTH = 5;
const PAINTED_BEAT_TICKS = 5;
const FLOCK_SPAN = 32;
const TRAVEL = VIEW_WIDTH + FLOCK_SPAN + BIRD_WIDTH * 2;
const WING_FRAMES = [
  [
    [0, 0, 1, 1],
    [4, 0, 1, 1],
    [1, 1, 3, 1],
  ],
  [
    [1, 0, 3, 1],
    [0, 1, 1, 1],
    [4, 1, 1, 1],
  ],
];

function drawBird(painter, { x, y, ticks }) {
  if (!isOnScreen(x, y, BIRD_WIDTH)) {
    return;
  }

  const left = Math.round(x);
  const top = Math.round(y);
  for (const [offsetX, offsetY, width, height] of WING_FRAMES[twoFrame(ticks, 9)]) {
    painter.rect(left + offsetX, top + offsetY, width, height);
  }
}

function drawPaintedBird(painter, { x, y, ticks }, { frames, sprites }) {
  const name = playingFrame({ frames, period: PAINTED_BEAT_TICKS }, ticks);
  drawPaintedAnimal(painter, sprites, name, { x, y, flip: true });
}

function flockOf(crossing) {
  const seed = crossing + SALT;

  return { seed, size: 3 + (hashInt(seed) % 3), lift: Math.round(trait(seed, 1) * 16) - 8 };
}

export function drawBirds(painter, { effect, tick, colors, sprites }) {
  const crossTicks = Math.min(effect.period, CROSS_TICKS);
  const crossing = Math.floor(tick / effect.period);
  const elapsed = tick - crossing * effect.period;
  if (elapsed >= crossTicks) {
    return;
  }

  const flock = flockOf(crossing);
  const leaderX = VIEW_WIDTH + BIRD_WIDTH - (elapsed / crossTicks) * TRAVEL;
  const { frames } = effect;
  const draw = frames ? drawPaintedBird : drawBird;
  painter.use(colors.bird);
  for (let i = 0; i < flock.size; i++) {
    const rank = Math.ceil(i / 2);
    const side = i % 2 ? -1 : 1;
    const bird = {
      x: leaderX + rank * 11 + trait(flock.seed, i + 2) * 3,
      y: effect.y + flock.lift + side * rank * 4 + Math.sin(tick * 0.06 + i * 1.3) * 1.5,
      ticks: tick + i * 5,
    };
    draw(painter, bird, { frames, sprites });
  }
}
