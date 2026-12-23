import { isParrying } from '../bosses/guard-counter.js';
import { isStone } from '../bosses/stone.js';

// how far his feet are over a shield bearer's own to strike over its top
const OVER_TOP = 8;

export function isGuarding(fighter) {
  if (fighter.airborne) {
    return false;
  }

  if (fighter.state === 'idle' || fighter.state === 'walk') {
    return true;
  }

  return fighter.state === 'attack' && fighter.move && fighter.moveTime < fighter.move.startup;
}

export function isFacing(target, attacker) {
  return (attacker.x - target.x) * target.facing > 0;
}

// heavy, charged, launching, diving and low hits get past a shield
function breaksGuard(move) {
  return (
    move.ultimate ||
    move.launch ||
    move.chargeLevel ||
    move.spike ||
    move.dive ||
    move.low ||
    move.damage >= 12
  );
}

// a hurdle held upright hides nothing from one who comes down over its top
const comesOver = (attacker, target) =>
  Boolean(target.def.openAbove && attacker.airborne) && attacker.y < target.y - OVER_TOP;

// a boss's guard turns every blow from the front but an ultimate (guard-counter.js)
export function blocksHit(attacker, target, move) {
  if (isStone(target)) {
    return true;
  }

  if (isParrying(target)) {
    return !move.ultimate && isFacing(target, attacker);
  }

  if (!target.def.shield || !isGuarding(target)) {
    return false;
  }

  if (breaksGuard(move) || comesOver(attacker, target)) {
    return false;
  }

  return isFacing(target, attacker);
}

export function canBeHit(target, move) {
  if (target.invincible > 0 || target.state === 'ko' || target.removed) {
    return false;
  }

  if (move.ultimate) {
    return true;
  }

  const { state } = target;

  return !(state === 'getup' || state === 'dash' || (state === 'down' && target.stateTime > 10));
}
