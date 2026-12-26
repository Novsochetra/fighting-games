import { smoothstep } from '../../../lib/math.js';
import { wrapX } from './motion.js';
import { heading, lerp } from './np-motion.js';

// the ways of the birds: one of a flock on its line, and one that comes down for a while. Each place
// names the `pose` the bird is in, which picks the pictures shown

function along(line, share) {
  const last = line.length - 1;
  const index = Math.min(last - 1, Math.floor(share * last));
  const step = share * last - index;
  const spots = [-1, 0, 1, 2].map((next) => line[Math.max(0, Math.min(last, index + next))]);

  return [0, 1].map((axis) => {
    const [before, from, to, after] = spots.map((spot) => spot[axis]);
    const bend = 2 * before - 5 * from + 4 * to - after;
    const turn = 3 * (from - to) + after - before;

    return from + 0.5 * step * (to - before + step * (bend + step * turn));
  });
}

const GLIDE = { every: 310, ticks: 84 };

// one bird of a flock: on the flock's long line, so many ticks behind its leader (`late`) and beside
// the line (`off`), closing up and falling back a little, holding its wings still now and then
export function flight({ line, ticks, every, late = 0, off = 0, bird = 0 }, time) {
  const local = wrapX(time, every) - late;
  if (local < 0 || local >= ticks) {
    return null;
  }

  const [x, y] = along(line, local / ticks);
  const isGliding = wrapX(local + bird * 97, GLIDE.every) < GLIDE.ticks;

  return {
    x: x + 3 * Math.sin(time / 170 + bird * 2),
    y: y + off + 2 * Math.sin(time / 130 + bird),
    direction: heading(line[line.length - 1][0] - line[0][0]),
    pose: isGliding ? 'glide' : 'beat',
  };
}

const COMING = [
  [0.55, 'beat'],
  [0.8, 'glide'],
  [0.88, 'bank'],
  [0.95, 'land-0'],
  [1, 'land-1'],
];
const STANDING = ['stand-0', 'stand-0', 'stand-1', 'stand-0', 'stand-2', 'stand-2'];
const LOOK_TICKS = 85;
const CROUCH_TICKS = 14;

function coming({ from, spot, come }, time) {
  const share = time / come;
  const slowed = 1 - (1 - share) ** 1.7;

  return {
    x: lerp(from[0], spot[0], slowed),
    y: lerp(from[1], spot[1], smoothstep(share)) - 7 * Math.sin(Math.PI * share ** 3),
    direction: heading(spot[0] - from[0]),
    pose: COMING.find(([until]) => share < until)[1],
  };
}

function going({ spot, to, go }, time) {
  const direction = heading(to[0] - spot[0]);
  if (time < CROUCH_TICKS) {
    return { x: spot[0], y: spot[1], direction, pose: 'stand-3' };
  }

  const share = (time - CROUCH_TICKS) / (go - CROUCH_TICKS);

  return {
    x: lerp(spot[0], to[0], share ** 1.4),
    y: lerp(spot[1], to[1], share ** 0.9),
    direction,
    pose: 'beat',
  };
}

export function visit(path, time) {
  const { come, every } = path;
  const local = wrapX(time, every);
  if (local < come) {
    return coming(path, local);
  }

  const { from, spot, stay } = path;
  const stood = local - come;
  if (stood < stay) {
    const pose = STANDING[Math.floor(stood / LOOK_TICKS) % STANDING.length];

    return { x: spot[0], y: spot[1], direction: heading(spot[0] - from[0]), pose };
  }

  return stood < stay + path.go ? going(path, stood - stay) : null;
}
