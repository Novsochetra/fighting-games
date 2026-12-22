import { VIEW_WIDTH } from '../../../config.js';
import { clamp } from '../../../lib/math.js';
import { trait, wrapX } from './motion.js';

const SALT = 47000;
const BEAT = 4;
// the drop, then its ring opening three times: half its width at its nearest to the eye
const HALVES = [0, 0.4, 0.7, 1];
const LIFE = BEAT * HALVES.length;
const NEAREST = 5;
const STRENGTH = [0.95, 0.9, 0.7, 0.4];

const between = ([first, last], share) => first + (last - first) * share;

// a drop in the water at a depth of its own: far ones many and small, near ones few and wide, each
// lying on the water as the camera goes by (`parallax`: of the first and the last of its `rows`)
function dropAt({ rows, parallax }, slot, { tick, cameraX }) {
  const time = tick + slot * 5;
  const seed = Math.floor(time / LIFE) * 61 + SALT;
  const depth = trait(seed, slot) ** 1.5;

  return {
    x: Math.round(
      wrapX(trait(seed, slot + 300) * VIEW_WIDTH - cameraX * between(parallax, depth), VIEW_WIDTH),
    ),
    row: Math.round(between(rows, depth)),
    beat: Math.floor((time % LIFE) / BEAT),
    size: between([0.45, 1], depth),
  };
}

export function dropsOn(effect, { tick, cameraX }) {
  const { count, comesOn: [from, to] = [-1, 0] } = effect;
  const falling = Math.round(count * clamp((cameraX - from) / (to - from), 0, 1));

  return Array.from({ length: falling }, (_, slot) => dropAt(effect, slot, { tick, cameraX }));
}

function drawRing(painter, { x, row, half, strength }) {
  painter
    .alpha(strength)
    .rect(x - half + 1, row + 1, half * 2 - 1, 1)
    .rect(x - half, row, 1, 1)
    .rect(x + half, row, 1, 1);
  painter.alpha(strength * 0.6).rect(x - half + 1, row - 1, half * 2 - 1, 1);
}

export function drawDropRings(painter, { effect, tick, cameraX, colors }) {
  painter.use(colors.rain);
  for (const { x, row, beat, size } of dropsOn(effect, { tick, cameraX })) {
    const strength = STRENGTH[beat];
    if (beat === 0) {
      painter.alpha(strength).rect(x, row - 2, 1, 2);
    } else {
      const half = Math.max(1, Math.round(NEAREST * size * HALVES[beat]));
      drawRing(painter, { x, row, half, strength });
    }
  }

  painter.alpha(1);
}
