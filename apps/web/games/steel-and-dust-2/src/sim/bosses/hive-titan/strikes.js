import { FX_COLORS } from '../../../art/fx-colors.js';
import { randomBetween } from '../../../lib/math.js';
import { applyHit } from '../../combat/apply-hit.js';
import { hurtBox, overlaps } from '../../combat/boxes.js';
import { heroesOf } from '../../coop/heroes.js';
import { hazardAttacker } from '../../hazards/hazard-attacker.js';

const THROWN = { knockdown: true, hitstop: 7, hitstun: 22 };

export const PALM_HIT = { ...THROWN, knockback: [2.8, -4.2], knockAway: true, hitstop: 9 };
export const SWEEP_HIT = { ...THROWN, knockback: [3.4, -3.4] };
export const CLAP_HIT = { ...THROWN, knockback: [2.6, -4.6], hitstop: 8 };
export const BITE_HIT = { ...THROWN, knockback: [4, -4.4], knockAway: true, hitstop: 9 };
export const RING_HIT = { ...THROWN, knockback: [2.4, -3.8] };

export function strikeHeroes(game, { area, x, direction = 1, damage, hit, struck }) {
  const attacker = hazardAttacker({ x, direction, side: 'enemy' }, 'hammer');
  const move = { damage, ...hit };
  for (const hero of heroesOf(game)) {
    const body = struck.has(hero) ? null : hurtBox(hero);
    const at = { x: hero.x, y: hero.y - 14 };
    if (body && overlaps(area, body) && applyHit(game, { attacker, target: hero, move, ...at })) {
      struck.add(hero);
    }
  }
}

const PEBBLES = [FX_COLORS.greyStoneDark, FX_COLORS.greyStone, FX_COLORS.greyStoneLight];

export function pebbles(game, { x, y, count, spread = 12, up = 0 }) {
  for (let i = 0; i < count; i++) {
    game.particles.push({
      kind: 'chunk',
      x: x + randomBetween(-spread, spread),
      y: y - randomBetween(0, 5),
      vx: randomBetween(-0.5, 0.5) * (1 + up * 0.4),
      vy: -randomBetween(up * 0.4, up),
      life: randomBetween(18, 30) | 0,
      maxLife: 30,
      color: PEBBLES[i % PEBBLES.length],
    });
  }
}
