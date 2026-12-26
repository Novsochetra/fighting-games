import { FX_COLORS } from '../../art/fx-colors.js';
import { addSparks } from '../fx/particles.js';
import { addBurst } from '../summons/bursts.js';
import { isInOpenPool, pavingOf, waterAtIt, waterOverIt, watersOf } from './false-naga-places.js';

// so much higher a small crown behind the paving stands clear of its top
const OVER_PAVING = 12;

// water thrown up from the pool at `x`, standing in it or going through it; behind the paving only
// what rises over its top is seen (`behind: 'paving'`), and the pool before the arch is stirred too
export function poolSplash(game, x, { scale = 1, vol = 1 } = {}) {
  const open = isInOpenPool(game, x);
  addBurst(game, {
    sprite: 'falseNagaSplash',
    x: Math.round(x),
    y: Math.round(waterAtIt(game, x)),
    scale,
    behind: open ? false : 'paving',
  });
  if (!open) {
    plopAt(game, x);
  }

  game.io.sfx('splash', false, { x, vol });
}

// the whole pool thrown up round it as it goes in, wide and then tall; the stones before it
// stand in front of it
export function greatSplash(game, x) {
  const y = Math.round(waterAtIt(game, x)) + 3;
  addBurst(game, { sprite: 'falseNagaSmack', x: Math.round(x), y, scale: 1, behind: 'paving' });
  poolSplash(game, x, { vol: 1.2 });
}

// the pool runs off to both sides of what goes through it, over the top of the stones before it; the open
// pool is narrow, so there its wave stands still and ends before the bank's first stone
const RUNS = { aside: 8, over: 6, drift: 0.8, wide: 36, bank: 4 };

function gushesFrom(game, x, direction) {
  const start = Math.round(x) + direction * RUNS.aside;
  const last = watersOf(game)[2].right - RUNS.bank - RUNS.wide;

  return direction > 0 && isInOpenPool(game, x) ? Math.min(start, last) : start;
}

export function gushAt(game, x) {
  const open = isInOpenPool(game, x);
  const y = Math.round(waterAtIt(game, x)) - (open ? 0 : RUNS.over);
  for (const direction of [-1, 1]) {
    addBurst(game, {
      sprite: 'falseNagaGush',
      x: gushesFrom(game, x, direction),
      y,
      scale: 1,
      direction,
      behind: open ? 'pools' : 'paving',
      drift: open ? 0 : direction * RUNS.drift,
    });
  }
}

export function plopAt(game, x) {
  const y = Math.round(waterOverIt(game, x)) + 1;
  addBurst(game, { sprite: 'falseNagaPlop', x: Math.round(x), y, scale: 1, behind: 'pools' });
}

export function boilAt(game, x) {
  ringAt(game, x);
  plopAt(game, x);
  if (!isInOpenPool(game, x)) {
    const at = { x: Math.round(x), y: Math.round(waterAtIt(game, x)) - OVER_PAVING };
    addBurst(game, { sprite: 'falseNagaPlop', ...at, scale: 1, behind: 'paving' });
    ringBehind(game, x);
  }
}

export function stoneSplash(game, { x, y }, { scale = 1, vol = 1 } = {}) {
  const at = { x: Math.round(x), y: Math.round(y) };
  addBurst(game, { sprite: 'falseNagaSplash', ...at, scale, behind: false });
  game.io.sfx('splash', false, { x, vol });
}

export function dropsUp(game, { x, y }, vol = 0.4) {
  addSparks(game, { x, y, count: 9, color: FX_COLORS.jadeFoam, speed: 2.2 });
  game.io.sfx('splash', false, { x, vol });
}

// a ring on the pool behind the paving, over its top: the half of it that can be seen
export function ringBehind(game, x) {
  const y = pavingOf(game).row - 1;
  addBurst(game, { sprite: 'falseNagaRing', x: Math.round(x), y, scale: 1, behind: 'paving' });
}

// a ring on the water before the stones, and on nothing but the water (render/fighters/false-naga.js)
export function ringAt(game, x) {
  const y = Math.round(waterOverIt(game, x)) + 1;
  addBurst(game, { sprite: 'falseNagaRing', x: Math.round(x), y, scale: 1, behind: 'pools' });
}
