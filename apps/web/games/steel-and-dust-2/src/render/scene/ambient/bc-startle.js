import { heroesOf } from '../../../sim/coop/heroes.js';

// who has been put to flight, and when; a new run starts with heroes of its own, and finds every
// one back on its spot
const fled = new WeakMap();

const isStale = (state, { game, tick }) =>
  !heroesOf(game).includes(state.hero) || tick < state.tick;

// what `spot` of the road (world x and screen row) has been doing since a hero came within `near`
// of it: how many ticks ago, and which way it flees; null while nobody has
export function takeFright(perch, spot, look) {
  const { game, tick } = look;
  if (!game?.player) {
    return null;
  }

  const state = fled.get(perch);
  if (state && !isStale(state, look)) {
    return { since: tick - state.tick, away: state.away };
  }

  const hero = heroesOf(game).find(
    (one) => Math.abs(one.x - spot.x) < perch.flees.near && one.y > spot.row - 72,
  );
  if (!hero) {
    fled.delete(perch);

    return null;
  }

  const away = spot.x < hero.x ? -1 : 1;
  fled.set(perch, { hero, tick, away });

  return { since: 0, away };
}
