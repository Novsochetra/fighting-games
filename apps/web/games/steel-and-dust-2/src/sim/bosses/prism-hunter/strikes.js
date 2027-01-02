import { applyHit } from '../../combat/apply-hit.js';
import { hurtBox, overlaps } from '../../combat/boxes.js';
import { heroesOf } from '../../coop/heroes.js';
import { hazardAttacker } from '../../hazards/hazard-attacker.js';
import { lineMeets } from './line-meets.js';

const BEAM_HALF = 3;

function strikeWhere(game, { meets, x, direction = 1, hit, struck }) {
  const attacker = hazardAttacker({ x, direction, side: 'enemy' }, 'hammer');
  for (const hero of heroesOf(game)) {
    const body = struck.has(hero) ? null : hurtBox(hero);
    const at = { x: hero.x, y: hero.y - 14 };
    if (body && meets(body) && applyHit(game, { attacker, target: hero, move: hit, ...at })) {
      struck.add(hero);
    }
  }
}

export const strikeArea = (game, { area, ...blow }) =>
  strikeWhere(game, { ...blow, meets: (body) => overlaps(area, body) });

export const strikeLight = (game, { legs, ...blow }) =>
  strikeWhere(game, {
    ...blow,
    meets: (body) => legs.some((leg) => lineMeets(body, leg, BEAM_HALF)),
  });
