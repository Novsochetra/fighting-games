import { screenEdges } from '../../fighters/arena-bounds.js';
import { currentZone } from '../../stage/mission.js';
import { groundAt } from '../../stage/terrain.js';

// where he rests on a road that has no perches of his: over the screen's two ends, and low in its
// middle; all of him is under the health bars there, the second hero's too
const ANYWHERE = [
  { at: 84, rise: 44, high: true },
  { at: 296, rise: 44, high: true },
  { at: 192, rise: 32 },
];
// behind a stone a hero is out of the pass for this far
const LEE = 38;

const ownPerches = (game) => currentZone(game)?.perches;

export const hasPerches = (game) => Boolean(ownPerches(game));

export function perchesOf(game) {
  const own = ownPerches(game);
  if (own) {
    return own;
  }

  const { left } = screenEdges(game);

  return ANYWHERE.map(({ at, rise, high }) => ({
    x: left + at,
    y: groundAt(game.terrain, left + at) - rise,
    high: Boolean(high),
  }));
}

export function middleOf(game) {
  const { left, right } = screenEdges(game);
  const x = (left + right) / 2;

  return { x, y: groundAt(game.terrain, x) };
}

export const nicheOf = (game) => currentZone(game)?.niche ?? null;

// a hero right behind one of the court's stones, seen from where the pass comes (`way`, the side he
// flies to), is out of its reach: the x of that stone's face to the pass, or null in the open
export function faceBefore(game, x, way) {
  const shelters = currentZone(game)?.shelters ?? [];
  const stone = shelters.find(([from, to]) =>
    way > 0 ? x > from && x < to + LEE : x < to && x > from - LEE,
  );

  return stone ? stone[way > 0 ? 0 : 1] : null;
}

export const isInLee = (game, x, way) => faceBefore(game, x, way) !== null;
