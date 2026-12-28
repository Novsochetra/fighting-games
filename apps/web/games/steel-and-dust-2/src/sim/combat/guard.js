import { isParrying } from '../bosses/guard-counter.js';
import { isStone } from '../bosses/stone.js';

export function isGuarding(fighter) {
  if (fighter.airborne) {
    return false;
  }

  if (fighter.state === 'idle' || fighter.state === 'walk') {
    return true;
  }

  return fighter.state === 'attack' && fighter.move && isGuardingThrough(fighter);
}

// a move may say itself how its shield is held (`guard`): up or down for the whole of it, or up
// to the tick it names
function isGuardingThrough({ move, moveTime }) {
  const { guard = moveTime < move.startup } = move;

  return typeof guard === 'number' ? moveTime < guard : guard;
}

export function isFacing(target, attacker) {
  return (attacker.x - target.x) * target.facing > 0;
}

// one with a smaller shield turns a single blow, then lowers it for a while (`shieldRest`)
export const holdsShield = ({ def, shieldRest }) => Boolean(def.shield) && !(shieldRest > 0);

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

// a shield with a top (`shieldTop`, world pixels over its bearer's feet) lets a blow from over it
// past: one struck by a hero whose feet are that high
function comesOver(attacker, target) {
  return Boolean(attacker.airborne) && attacker.y <= target.y - (target.def.shieldTop ?? Infinity);
}

// a boss's guard turns every blow from the front but an ultimate (guard-counter.js), and a boss
// turned to stone turns every blow there is
export function blocksHit(attacker, target, move) {
  if (isStone(target)) {
    return true;
  }

  if (isParrying(target)) {
    return !move.ultimate && isFacing(target, attacker);
  }

  if (!holdsShield(target) || !isGuarding(target)) {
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
