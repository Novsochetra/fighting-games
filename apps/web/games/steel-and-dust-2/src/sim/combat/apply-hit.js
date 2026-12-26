import { COLORS } from '../../art/colors.js';
import { hairShare } from '../bosses/ap-hair.js';
import { takenOf } from '../bosses/held-health.js';
import { isPlayer } from '../fighters/loadout.js';
import { addFloatText } from '../fx/effects.js';
import { isFightOver } from '../stage/loot-time.js';
import { burstOnLanding } from '../fighters/fight-trail.js';
import { burstOnBlow } from '../summons/move-fires.js';
import { burstMaterial } from '../fx/material-bursts.js';
import { scatterFeathers } from '../fx/phoenix-feathers.js';
import { afflictTarget } from './afflict.js';
import { armorFlashOf } from './armor-flash.js';
import { blockHit } from './block-hit.js';
import { endCombo } from './combo.js';
import { isExposed } from './exposed.js';
import { blocksHit, canBeHit, isFacing, isGuarding } from './guard.js';
import { answerHit, ringRest } from './hit-answer.js';
import { damageOf } from './hit-damage.js';
import { feelHit, showBigHit, showDamageNumber, showImpact } from './hit-feedback.js';
import { absorbsHit, reactToHit } from './hit-reaction.js';
import { knockOut } from './knock-out.js';
import { shout } from './sounds.js';
import { addUltMeter, meterForHit } from './ult-bar.js';

function hitDirection({ attacker, target, move }) {
  if (move.knockAway) {
    return target.x >= attacker.x ? 1 : -1;
  }

  return attacker.facing;
}

function announceGuardBreak(game, { attacker, target }) {
  if (target.def.shield && isGuarding(target) && isFacing(target, attacker)) {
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

function freezeOnHit({ attacker, target, move }, taken) {
  const least = move.spares ? Math.min(target.hp, 1) : -Infinity;
  target.hp = Math.max(target.hp - taken, least);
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
  chargeMeters(game, hit, damage);
  const taken = takenOf(hit.target, damage);
  freezeOnHit(hit, taken);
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

  const isHeld = damage > 0 && taken === 0;
  if (!isHeld) {
    showDamageNumber(game, hit, { direction, damage: taken });
  }

  feelHit(game, hit, { direction, big });
  answerHit(game, hit, isHeld);
  scoreHit(game, hit, damage);
  const knockback = (lastMultiHit && move.finalKnockback) || move.knockback;

  return { big, knockdown, knockback };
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

  if (blocksHit(hit.attacker, target, move)) {
    return blockHit(game, hit);
  }

  announceGuardBreak(game, hit);
  const direction = hitDirection(hit);
  const damage = damageOf(game, target, move) * hairShare(game, hit);
  const { big, knockdown, knockback } = landHit(game, hit, damage, direction);
  if (target.hp <= 0) {
    target.hp = 0;
    knockOut(game, target, direction);
    return true;
  }

  if (target.side === 'enemy') {
    shout(game, target, big ? 'big' : 'hurt');
  }

  // an overheated boss takes every hit where it stands and stays overheated
  if (isExposed(target)) {
    ringRest(game, target);
    return true;
  }

  if (absorbsHit(target, move, damage)) {
    target.armorFlash = armorFlashOf(target);
    target.flashTime = 0;
    game.io.sfx('armor', false, { x: target.x });
    return true;
  }

  reactToHit(game, target, { move, direction, knockback, knockdown });
  afflictTarget(game, target, move);

  return true;
}
