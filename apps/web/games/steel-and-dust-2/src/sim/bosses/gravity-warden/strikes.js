import { applyHit } from '../../combat/apply-hit.js';
import { hurtBox, overlaps } from '../../combat/boxes.js';
import { heroesOf } from '../../coop/heroes.js';
import { hazardAttacker } from '../../hazards/hazard-attacker.js';

export function strikeHeroes(game, { area, x, direction = 1, hit, struck }) {
  const attacker = hazardAttacker({ x, direction, side: 'enemy' }, 'hammer');
  for (const hero of heroesOf(game)) {
    const body = struck.has(hero) ? null : hurtBox(hero);
    const at = { x: hero.x, y: hero.y - 14 };
    if (body && overlaps(area, body)) {
      if (applyHit(game, { attacker, target: hero, move: hit, ...at })) {
        struck.add(hero);
      }
    }
  }
}
