import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { isParrying, parryHit } from '../bosses/guard-counter.js';
import { isStone } from '../bosses/stone.js';
import { isPlayer } from '../fighters/loadout.js';
import { addImpact } from '../fx/effects.js';
import { ringGong } from '../fx/gong-ring.js';
import { addSparks } from '../fx/particles.js';
import { showHint } from '../hints.js';
import { isHero } from '../coop/heroes.js';
import { missionOf } from '../stage/mission.js';
import { hurtBox, isOutOfReach, overlaps, swingBox } from './boxes.js';
import { sayGuard } from './say-block.js';
import { boardContact, wearBoard } from './wood-board.js';

// clear of his face
const OVER_HEAD = 42;

function strikeShield(game, target, { x, y }) {
  if (target.def.gong) {
    ringGong(game, target, { x, y });
    return;
  }

  const color = target.def.woodBoard ? FX_COLORS.boardSpark : COLORS.ice;
  addSparks(game, { x, y, count: 7, color, speed: 2.4 });
  addImpact(game, { x, y, big: false, color, bladed: false, direction: -target.facing });
}

function contactOf(game, target, hit) {
  if (target.def.woodBoard) {
    return boardContact(target, hit);
  }

  const y = target.y - 20 * target.scale;
  const wordY = missionOf(game).crew ? target.y - OVER_HEAD * target.scale : y - 8;

  return { x: target.x + target.facing * 9 * target.scale, y, wordY };
}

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

function glance(game, { target, x, y }) {
  target.armorFlash = 4;
  addSparks(game, { x, y, count: 8, color: COLORS.gold, speed: 2.8 });
  addImpact(game, {
    x,
    y,
    big: false,
    color: COLORS.gold,
    bladed: false,
    direction: -target.facing,
  });
}

function ringOut(game, { x, y }) {
  addSparks(game, { x, y, count: 8, color: COLORS.cream, speed: 2.8 });
  game.floaters.push({ x, y: y - 8, text: 'stone', color: COLORS.slate, time: 0 });
}

// a flurry of blows on stone rings out now and then, not at every one of them
function ringOffStone(game, hit) {
  if (reachesTwin(game, hit)) {
    return true;
  }

  const { attacker, target, x } = hit;
  attacker.hitstop = Math.max(attacker.hitstop || 0, 3);
  bounceOff(attacker);
  if (target.blockFlash > 0) {
    return true;
  }

  target.blockFlash = 10;
  game.io.sfx('armor', false, { x, rate: 0.8 });
  (target.def.glances ? glance : ringOut)(game, hit);

  return true;
}

// one who is not there (up out of sight, or gone into the dust) gives nothing to ring off
const meetStone = (game, hit) => !isOutOfReach(hit.target) && ringOffStone(game, hit);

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
    return meetStone(game, hit);
  }

  const at = contactOf(game, target, hit);
  target.blockFlash = 10;
  target.shieldRest = target.def.shieldRest;
  target.vx = -target.facing * 0.9;
  attacker.hitstop = Math.max(attacker.hitstop || 0, 3);
  target.hitstop = 3;
  strikeShield(game, target, at);
  game.io.sfx(target.def.blockSound ?? 'armor', false, { x: at.x });
  bounceOff(attacker);

  sayGuard(game, target, at);
  if (target.def.woodBoard) {
    wearBoard(game, target, at);
  }

  showHint(game, target.def.hint ?? missionOf(game).crew?.hints?.[target.kind] ?? 'shield');

  return true;
}
