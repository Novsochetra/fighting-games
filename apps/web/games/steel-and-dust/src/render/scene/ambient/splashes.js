import { VIEW_WIDTH } from '../../../config.js';
import { drawFx } from './fx-sprite.js';
import { trait } from './motion.js';

const SALT = 29000;
// a splash's frames in turn, [sprite, ticks]: the crown, its fall, then the rings spreading
const FRAMES = [
  ['fx-splash-a', 3],
  ['fx-splash-b', 3],
  ['fx-ring-a', 3],
  ['fx-ring-b', 2],
];
const LIFE = FRAMES.reduce((sum, [, ticks]) => sum + ticks, 0);

function frameAt(age) {
  let left = age;
  for (const [name, ticks] of FRAMES) {
    if (left < ticks) {
      return name;
    }

    left -= ticks;
  }

  return null;
}

// one splash's frame with its middle on `x`, standing on the walk line, or a pale fleck there
// where the painted splash is missing
function drawSplash(painter, { sprites, name, x, y }) {
  const image = sprites?.[name]?.image;
  const box = { x: x - ((image?.width ?? 0) >> 1), y: y - (image?.height ?? 0) + 1 };
  if (!drawFx(painter, sprites, name, box)) {
    painter.rect(x, y - 1, 2, 1);
  }
}

// rain splashing on the walk line (`y`), `perSecond` drops at a time picked by each drop's hash
export function drawSplashes(painter, { effect, tick, colors, sprites = null }) {
  const every = 60 / effect.perSecond;
  const newest = Math.floor(tick / every);
  painter.use(colors.rain).alpha(0.8);
  for (let drop = newest; drop > newest - Math.ceil(LIFE / every) - 1; drop--) {
    const age = tick - Math.floor(drop * every);
    const name = age >= 0 && frameAt(age);
    if (name) {
      const x = Math.round(trait(drop + SALT, 1) * VIEW_WIDTH);
      drawSplash(painter, { sprites, name, x, y: effect.y });
    }
  }

  painter.alpha(1);
}
