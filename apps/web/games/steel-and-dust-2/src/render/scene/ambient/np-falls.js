import { TAU, wrapX } from './motion.js';
import { heading, lerp } from './np-motion.js';

// the ways of what is light: a butterfly, a leaf, a petal. A place may name the `pose` it is in, which
// picks the pictures shown, and how much of it still shows (`alpha`)

export function flit({ x, y, reach: [across, up], pace }, time) {
  const turn = (time / pace) * TAU;

  return {
    x: x + across * (Math.sin(turn) + 0.3 * Math.sin(turn * 2.7 + 1)),
    y: y + up * Math.sin(turn * 1.6 + 2) + 1.6 * Math.sin(time / 7),
    direction: heading(Math.cos(turn) + 0.8 * Math.cos(turn * 2.7 + 1)),
  };
}

const FADING = 60;

// a leaf or a petal that comes down swinging, lies where it fell or drifts on the water (`floats`, how
// far), then is gone a step at a time
export function settle({ from, to, ticks, stay, every, sway = 6, floats = 0 }, time) {
  const local = wrapX(time, every);
  if (local >= ticks + stay) {
    return null;
  }

  if (local < ticks) {
    const share = local / ticks;
    const swing = Math.sin(share * TAU * 2.5) * (1 - share * 0.6);

    return {
      x: lerp(from[0], to[0], share) + sway * swing,
      y: lerp(from[1], to[1], share),
      direction: 1,
    };
  }

  const lain = local - ticks;
  const left = Math.min(1, (stay - lain) / FADING);

  return {
    x: to[0] + floats * (lain / stay),
    y: to[1],
    direction: 1,
    pose: 'lying',
    alpha: Math.ceil(left * 3) / 3,
  };
}
