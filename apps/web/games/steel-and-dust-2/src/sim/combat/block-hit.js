import { COLORS } from '../../art/colors.js';
import { isParrying, parryHit } from '../bosses/guard-counter.js';
import { isStone } from '../bosses/stone.js';
import { isPlayer } from '../fighters/loadout.js';
import { addImpact } from '../fx/effects.js';
import { addSparks } from '../fx/particles.js';
import { showHint } from '../hints.js';
import { isHero } from '../coop/heroes.js';
import { hurtBox, overlaps, swingBox } from './boxes.js';

function bounceOff(attacker) {
  if (!isPlayer(attacker) || attacker.state !== 'attack') {
    return;
  }

  attacker.hitConfirmed = true;
  if (!attacker.airborne) {
    attacker.vx = -attacker.facing * 1.3;
  }
}

// a hero's swing at one of a pair that also reaches the other, stone behind it, is all the first's
function reachesTwin(game, { attacker, target, move }) {
  if (!target.twin || isStone(target.twin) || !isHero(game, attacker)) {
    return false;
  }

  const body = attacker.state === 'attack' && hurtBox(target.twin);

  return Boolean(body) && overlaps(swingBox(attacker, move), body);
}

// a flurry of blows on stone rings out now and then, not at every one of them
function ringOffStone(game, hit) {
  if (reachesTwin(game, hit)) {
    return true;
  }

  const { attacker, target, x, y } = hit;
  attacker.hitstop = Math.max(attacker.hitstop || 0, 3);
  bounceOff(attacker);
  if (target.blockFlash > 0) {
    return true;
  }

  target.blockFlash = 10;
  addSparks(game, { x, y, count: 8, color: COLORS.cream, speed: 2.8 });
  game.io.sfx('armor', false, { x, rate: 0.8 });
  game.floaters.push({ x, y: y - 8, text: 'stone', color: COLORS.slate, time: 0 });

  return true;
}

// whether the blow connected: a block does, so the striker's follow-up plays; the hero's parried
// blow does not, the hero already reeling (guard-counter.js), but a parried shot or summon is
// spent on the guard as on a block, or it would strike him again from behind as it passes
export function blockHit(game, hit) {
  const { attacker, target } = hit;
  if (isParrying(target)) {
    parryHit(game, hit);
    return !isHero(game, attacker);
  }

  if (isStone(target)) {
    return ringOffStone(game, hit);
  }

  const x = target.x + target.facing * 9 * target.scale;
  const y = target.y - 20 * target.scale;
  target.blockFlash = 10;
  target.vx = -target.facing * 0.9;
  attacker.hitstop = Math.max(attacker.hitstop || 0, 3);
  target.hitstop = 3;
  addSparks(game, { x, y, count: 7, color: COLORS.ice, speed: 2.4 });
  addImpact(game, {
    x,
    y,
    big: false,
    color: COLORS.ice,
    bladed: false,
    direction: -target.facing,
  });
  game.io.sfx(target.def.blockSound ?? 'armor', false, { x });
  bounceOff(attacker);

  game.floaters.push({ x, y: y - 8, text: 'block', color: COLORS.ice, time: 0 });
  showHint(game, 'shield');

  return true;
}
