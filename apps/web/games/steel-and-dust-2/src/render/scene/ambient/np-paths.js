import { smoothstep } from '../../../lib/math.js';
import { TAU, wrapX } from './motion.js';
import { flit, settle } from './np-falls.js';
import { flight, visit } from './np-flights.js';
import { heading, lerp } from './np-motion.js';
import { shoal } from './np-shoal-path.js';

// where a small thing is on a tick, along each kind of way: {x, y, direction}, or null while it is
// away. `share` (0..1) picks its picture in place of the beat, `pose` one of the mover's own `poses`,
// `alpha` thins it; `screen` says x is already counted on the screen. All from the tick and the hero's
// place, so a replay draws the same frames

// round and round a spot on two beats that never quite meet
function wander({ x, y, reach: [across, down], pace }, time) {
  const turn = (time / pace) * TAU;

  return {
    x: x + across * (Math.sin(turn) + 0.25 * Math.sin(turn * 2.7 + 1)),
    y: y + down * Math.sin(turn * 1.6 + 2),
    direction: heading(Math.cos(turn) + 0.675 * Math.cos(turn * 2.7 + 1)),
  };
}

function hover({ spots, stay, dart }, time) {
  const step = stay + dart;
  const index = Math.floor(wrapX(time, step * spots.length) / step);
  const [fromX, fromY] = spots[index];
  const [toX, toY] = spots[(index + 1) % spots.length];
  const local = wrapX(time, step);
  const direction = heading(toX - fromX);
  if (local < stay) {
    return { x: fromX, y: fromY + Math.round(Math.sin(local / 5)), direction };
  }

  const share = smoothstep((local - stay) / dart);

  return { x: lerp(fromX, toX, share), y: lerp(fromY, toY, share), direction };
}

function swim({ x: [from, to], y, ticks, rest = 0, bob = 1 }, time) {
  const leg = ticks + rest;
  const local = wrapX(time, leg * 2);
  const isBack = local >= leg;
  const share = smoothstep((local % leg) / ticks);

  return {
    x: isBack ? lerp(to, from, share) : lerp(from, to, share),
    y: y + bob * Math.sin(time / 37),
    direction: heading(isBack ? from - to : to - from),
  };
}

function cross({ from, to, ticks, every = ticks, bob = 0, sway = 0 }, time) {
  const local = wrapX(time, every);
  if (local >= ticks) {
    return null;
  }

  const share = local / ticks;

  return {
    x: lerp(from[0], to[0], share) + sway * Math.sin(share * TAU * 2),
    y: lerp(from[1], to[1], share) + bob * Math.sin(share * TAU * 3),
    direction: heading(to[0] - from[0]),
  };
}

function leap({ from, to, height, ticks, every }, time) {
  const local = wrapX(time, every);
  if (local >= ticks) {
    return null;
  }

  const share = local / ticks;

  return {
    x: lerp(from[0], to[0], share),
    y: lerp(from[1], to[1], share) - height * 4 * share * (1 - share),
    direction: heading(to[0] - from[0]),
    share,
  };
}

function once({ x, y, ticks, every }, time) {
  const local = wrapX(time, every);

  return local < ticks ? { x, y, direction: 1, share: local / ticks } : null;
}

// moved by the hero's walk, not by time: from one spot to another as he goes `when` from its first
// offset to its second, so it happens in front of him and only then
function pass({ from, to, when: [start, end] }, time, { hero }) {
  const share = hero === null ? -1 : (hero - start) / (end - start);
  if (share < 0 || share > 1) {
    return null;
  }

  return {
    x: lerp(from[0], to[0], share),
    y: lerp(from[1], to[1], share) + Math.sin(time / 23),
    direction: heading(to[0] - from[0]),
  };
}

// a band of copies sliding over the screen for ever, `cycle` px before one comes round again
function stream({ x, y, speed, cycle, width }, time, { cameraX, parallax }) {
  const left = wrapX(x + speed * time - cameraX * parallax, cycle) - width;

  return { x: left + width / 2, y, direction: 1, screen: true };
}

const PATHS = {
  wander,
  hover,
  swim,
  cross,
  leap,
  once,
  pass,
  stream,
  flight,
  visit,
  flit,
  settle,
  shoal,
};

export const placeOnPath = (path, tick, view) =>
  PATHS[path.kind](path, tick + (path.start ?? 0), view);
