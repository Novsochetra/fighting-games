import { COLORS } from '../../art/colors.js';
import { hairShare } from '../bosses/ap-hair.js';
import { countedOf, hpAfter, isHeld } from '../bosses/held.js';
import { isPlayer } from '../fighters/loadout.js';
import { addFloatText } from '../fx/effects.js';
import { isFightOver } from '../stage/loot-time.js';
import { burstOnLanding } from '../fighters/fight-trail.js';
import { burstOnBlow } from '../summons/move-fires.js';
import { burstMaterial } from '../fx/material-bursts.js';
import { scatterFeathers } from '../fx/phoenix-feathers.js';
import { afflictTarget } from './afflict.js';
import { endCombo } from './combo.js';
import { canBeHit, holdsShield, isFacing, isGuarding } from './guard.js';
import { answerHit } from './hit-answer.js';
import { damageOf } from './hit-damage.js';
import { feelHit, showBigHit, showDamageNumber, showImpact } from './hit-feedback.js';
import { reactToHit, standsThrough } from './hit-reaction.js';
import { knockOut } from './knock-out.js';
import { meetGuard } from './meet-guard.js';
import { shout } from './sounds.js';
import { addUltMeter, meterForHit } from './ult-bar.js';

function hitDirection({ attacker, target, move }) {
  if (move.knockAway) {
    return target.x >= attacker.x ? 1 : -1;
  }

  return attacker.facing;
}

function announceGuardBreak(game, { attacker, target }) {
  if (holdsShield(target) && isGuarding(target) && isFacing(target, attacker)) {
    addFloatText(game, {
      x: target.x,
      y: target.y - 44 * target.scale,
      text: 'guard break!',
      color: COLORS.orange,
    });
    game.io.sfx('break');
  }
}

function chargeMeters(game, hit, damage) {
  addUltMeter(game, meterForHit(game, hit, damage));
}

function freezeOnHit(game, { attacker, target, move }, damage) {
  target.hp = hpAfter(game, target, damage, move.spares);
  target.hpBarTime = 90;
  target.flashTime = 4;
  attacker.hitstop = move.hitstop;
  target.hitstop = move.hitstop;
  target.hitShake = move.hitstop;
}

function countPlayerHit(game, { attacker, move }, damage) {
  const combo = game.combo;
  combo.count++;
  combo.timer = 110;
  combo.damage += damage;
  combo.bump = 6;
  game.score += Math.round(damage * 10 * (1 + Math.min(combo.count, 50) / 25));
  if (attacker.airborne && attacker.airHits < 5 && !move.dive && !move.ultimate) {
    attacker.vy = Math.min(attacker.vy, -1.4);
    attacker.airHits++;
  }
}

function isLastOfMultiHit({ attacker, move }) {
  return !move.multiHit || attacker.moveTime >= move.startup + move.active - move.multiHit;
}

function isBigHit(move, knockdown) {
  return move.hitstop >= 9 || move.launch || knockdown || (move.ultimate && move.launch);
}

function scoreHit(game, hit, damage) {
  hit.attacker.hitConfirmed = true;
  if (isPlayer(hit.attacker)) {
    countPlayerHit(game, hit, damage);
  } else {
    endCombo(game);
    game.io.sfx('voiceHero', false, { x: hit.target.x });
  }
}

function landHit(game, hit, damage, direction) {
  const { move } = hit;
  const lastMultiHit = isLastOfMultiHit(hit);
  const knockdown = move.knockdown && lastMultiHit;
  const held = isHeld(game, hit.target);
  chargeMeters(game, hit, damage);
  const counted = countedOf(game, hit.target, damage);
  freezeOnHit(game, hit, damage);
  const color = showImpact(game, hit, { direction, hitstop: move.hitstop });
  burstMaterial(game, hit, direction);
  if (move.splinters) {
    burstMaterial(game, { ...hit, target: { def: { material: move.splinters } } }, direction);
  }

  scatterFeathers(game, hit, direction);
  burstOnBlow(game, hit);
  burstOnLanding(game, hit);
  const big = isBigHit(move, knockdown);
  if (big) {
    showBigHit(game, hit, { direction, hitstop: move.hitstop, color });
  } else {
    game.camera.kickX += direction * 0.5;
  }

  if (!held) {
    showDamageNumber(game, hit, { direction, damage: counted });
  }

  feelHit(game, hit, { direction, big, damage });
  answerHit(game, hit, held);
  scoreHit(game, hit, damage);
  const knockback = (lastMultiHit && move.finalKnockback) || move.knockback;

  return { big, knockdown, knockback, held };
}

// once the mission's boss is down, a shot still in flight or a pool still burning on the road
// must not knock out the hero gathering its loot or standing over the clear
function sparesHero(game, target) {
  return isPlayer(target) && isFightOver(game);
}

// hit = { attacker, target, move, x, y }; returns whether the hit connected (blocks count)
export function applyHit(game, hit) {
  const { target, move } = hit;
  if (!canBeHit(target, move) || sparesHero(game, target)) {
    return false;
  }

  const met = meetGuard(game, hit);
  if (met !== null) {
    return met;
  }

  announceGuardBreak(game, hit);
  const direction = hitDirection(hit);
  const damage = damageOf(game, target, move) * hairShare(game, hit);
  const { big, knockdown, knockback, held } = landHit(game, hit, damage, direction);
  if (target.hp <= 0) {
    target.hp = 0;
    knockOut(game, target, direction);
    return true;
  }

  if (target.side === 'enemy') {
    shout(game, target, big ? 'big' : 'hurt');
  }

  if (standsThrough(game, target, { move, damage, held })) {
    return true;
  }

  reactToHit(game, target, { move, direction, knockback, knockdown });
  afflictTarget(game, target, move);

  return true;
}
