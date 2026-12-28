import { clamp } from '../../../lib/math.js';

// a lamp that waits for the heroes (`passed`) is lit as the first of them comes this near, and is out
// again only when they are far behind it once more, as at the start of a new run
const NEAR = 70;
const FAR = 420;
// it catches, all but goes out, and burns: [ticks since, strength]
const CATCHES = [0.5, 0.9, 0.25, 0.6, 0.35, 0.8, 1];
const CATCH_TICKS = 5;

const middleOf = (values) =>
  Math.round(values.reduce((sum, value) => sum + value, 0) / values.length);

export const flameOf = ({ art, left, top }) => ({
  x: left + middleOf(art.lit.map(([x]) => x)),
  y: top + middleOf(art.lit.map(([, y]) => y)),
});

const foremost = (game) =>
  Math.max(...game.fighters.filter(({ side }) => side === 'player').map(({ x }) => x));

const litAt = new WeakMap();

function markLit(game, x) {
  let lit = litAt.get(game);
  if (!lit) {
    lit = new Map();
    litAt.set(game, lit);
  }

  const ahead = x - foremost(game);
  if (ahead > FAR || lit.get(x) > game.tickCount) {
    lit.delete(x);
  }

  if (ahead <= NEAR && !lit.has(x)) {
    lit.set(x, game.tickCount);
  }

  return lit.get(x) ?? null;
}

function strengthSince(age) {
  const step = clamp(Math.floor(age / CATCH_TICKS), 0, CATCHES.length - 1);

  return CATCHES[step];
}

export function lightLamp({ x, passed }, game) {
  if (!passed) {
    return 1;
  }

  const since = markLit(game, x);

  return since === null ? 0 : strengthSince(game.tickCount - since);
}

const SHOWS = 0.3;

export const burnsFor = (game) => (piece) =>
  lightLamp({ x: flameOf(piece).x, passed: true }, game) > SHOWS;
