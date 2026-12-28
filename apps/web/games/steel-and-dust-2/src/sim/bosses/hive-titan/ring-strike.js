import { hurtBox } from '../../combat/boxes.js';
import { heroesOf } from '../../coop/heroes.js';
import { RING_HIT, strikeHeroes } from './strikes.js';

const DAMAGE = 14;
// how high over the floor the way through is, on the ring's open side
export const GAP_TALL = 58;
const THICK = 3;
// so near its middle a ring has no sides left
const NO_SIDES = 14;

const reachAt = ({ radius, y }, row) => Math.sqrt(Math.max(0, radius ** 2 - (row - y) ** 2));

export function ringMeets(ring, body) {
  const middle = body.x + body.width / 2;
  const away = Math.abs(middle - ring.x);
  const side = Math.sign(middle - ring.x) || 1;
  if (side === ring.gap && away > NO_SIDES) {
    return false;
  }

  const row = Math.min(body.y + body.height / 2, ring.y);
  const before = reachAt({ ...ring, radius: ring.was }, row) + THICK;
  const now = reachAt(ring, row) - THICK;

  return away <= before && away >= now;
}

export function strikeRing(game, ring) {
  for (const hero of heroesOf(game)) {
    const body = hurtBox(hero);
    if (body && ringMeets(ring, body)) {
      const direction = Math.sign(ring.x - hero.x) || 1;
      strikeHeroes(game, {
        area: body,
        x: hero.x - direction,
        direction,
        damage: DAMAGE,
        hit: RING_HIT,
        struck: ring.struck,
      });
    }
  }
}
