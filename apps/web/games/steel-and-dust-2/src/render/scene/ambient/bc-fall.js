import { lastOf } from '../../../lib/lists.js';
import { trait, wrapX } from './motion.js';
import { cycled, drawStanding } from './bc-draw.js';

const SALT = 67000;
const FADE = 30;

// a leaf or a straw of its `every` ticks: it comes off somewhere along `spread`, falls turning and
// swinging, carried by the wind (`drift`), lies where it lands (`lies` ticks) and is gone
export function fallAt(fall, tick) {
  const { x, y, floor, every, speed, spread = 0, sway = 0, drift = 0, lies = 0, start = 0 } = fall;
  const time = tick + start;
  const cycle = Math.floor(time / every);
  const age = wrapX(time, every);

  const air = (floor - y) / speed;
  const from = x + (trait(SALT + Math.round(x), cycle) - 0.5) * spread;
  const falls = Math.min(age, air);
  const at = {
    x: from + drift * falls + Math.sin(falls * 0.07 + cycle) * sway,
    y: y + speed * falls,
  };

  if (age < air) {
    // one that never lies fades while it still flies
    const thinning = lies ? 1 : (air - age) / FADE;

    return { ...at, landed: false, alpha: Math.min(1, age / 10, thinning) };
  }

  const left = air + lies - age;

  return left > 0 ? { ...at, landed: true, alpha: Math.min(1, left / FADE) } : null;
}

export function drawBcFall(painter, { effect, tick, cameraX, sprites }) {
  const shift = cameraX * (effect.parallax ?? 1);

  for (const fall of effect.falls) {
    const at = fallAt(fall, tick);
    if (at) {
      const name = at.landed ? lastOf(fall.frames) : cycled(fall.frames, tick, fall.period);
      drawStanding(painter, sprites, name, { x: at.x - shift, foot: at.y, alpha: at.alpha });
    }
  }
}
