import { LURE, LURE_FRIGHT } from '../../data/lure.js';
import { clamp, smoothstep } from '../../lib/math.js';
import { heroesOf, inFight, leadHero } from '../coop/heroes.js';
import { groundAt } from './terrain.js';

const FALLEN = new Set(['landed', 'rested', 'gone']);
const DIP = 14;
const BECKON_EVERY = 210;
const BECKON_REACH = 16;
// she sees a step in the ground coming, by where she will be so many ticks on
const FORESEEN = [0, 8, 16, 24, 32];

// she goes before the first hero who can still follow her, not one who fell further on
export function herHero(game) {
  const following = heroesOf(game).filter(inFight);

  return following.length
    ? following.reduce((first, hero) => (hero.x > first.x ? hero : first))
    : leadHero(game);
}

export const stopOf = (lure) => lure.stops[lure.stop] ?? null;

// never nearer the hero than she lets him come, nor further on than he follows
const ledFor = (x, heroX) => clamp(x, heroX + LURE.near, heroX + LURE.ahead);

const nearby = (things, stop) => things.filter(({ x }) => Math.abs(x - stop.x) <= LURE.about);

// what a stop waits for, by the name it gives (`until`)
const DONE = {
  loot: (game, stop) => nearby(game.breakables, stop).every(({ broken }) => broken),
  stones: (game, stop) => nearby(game.fallingBlocks, stop).every(({ state }) => FALLEN.has(state)),

  fright: (_game, _stop, { ran, ranFor, since }) =>
    (ran >= LURE_FRIGHT.raiders && ranFor >= LURE_FRIGHT.lingers) || since >= LURE_FRIGHT.after,
};

// a stop has done its work once the hero has come near and it has shown him what it had to, or he
// has gone on past it
export function isStopDone(game, lure, heroX) {
  const stop = stopOf(lure);
  if (lure.met === 0) {
    return false;
  }

  const why = DONE[stop.until];

  return why
    ? heroX > stop.x + LURE.past || why(game, stop, lure)
    : lure.met >= (stop.until ?? LURE.rest);
}

// now and then, while she waits, she dips toward him as if to say: here
export const beckonAt = (time) => Math.max(0, Math.sin((time / BECKON_EVERY) * Math.PI * 2)) ** 3;

// she is never still: two slow waves that never quite meet, and a shiver over them
export function breathAt(time) {
  return {
    x: 9 * Math.sin(time / 53) + 4 * Math.sin(time / 23 + 1.3),
    y: 6 * Math.sin(time / 37 + 0.7) + 2.5 * Math.sin(time / 16),
  };
}

// between two stops she sinks and lifts again; at one she hangs over it
function heightOf({ leg, x }, stop) {
  const share = stop.x === leg.x ? 1 : clamp((x - leg.x) / (stop.x - leg.x), 0, 1);

  return leg.y + (stop.y - leg.y) * smoothstep(share) + DIP * Math.sin(share * Math.PI);
}

const lowestRow = (terrain, { x, vx }) =>
  Math.min(...FORESEEN.map((ticks) => groundAt(terrain, x + vx * ticks))) - LURE.clear;

export function goalOf(game, lure, heroX) {
  const stop = stopOf(lure) ?? { x: lure.out, y: lure.leg.y };
  const isWaiting = lure.state === 'waiting';
  const breath = breathAt(lure.time);
  const beckon = isWaiting ? BECKON_REACH * beckonAt(lure.time) : 0;

  const x = isWaiting ? Math.max(stop.x, heroX + LURE.near) : ledFor(stop.x, heroX);
  const y = heightOf(lure, stop) + breath.y;

  return {
    x: x + breath.x - beckon,
    y: Math.min(y, lowestRow(game.terrain, lure)),
  };
}

// she hesitates: a pace that comes and goes, never on one beat
export function paceAt(time) {
  const will = 0.5 + 0.5 * Math.sin(time * 0.021 + 2 * Math.sin(time * 0.008));

  return LURE.slow + (LURE.glide - LURE.slow) * smoothstep(will);
}
