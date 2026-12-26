import { swayBack } from '../bosses/ap-flight.js';
import { isSteady } from '../bosses/false-naga-steady.js';
import { releaseToken } from '../fighters/tokens.js';
import { letGo } from '../fx/kept-gear.js';
import { isShed } from './hit-damage.js';

function launchOrKnock(target, { move, direction, knockback, knockdown }) {
  const decay = Math.max(0.4, 1 - target.juggleCount * 0.06);
  const bossScale = target.def.boss ? 0.55 : 1;
  if (move.spike && target.airborne) {
    target.state = 'juggle';
    target.vy = 5;
    target.vx = direction;
    target.groundBounce = !target.groundBounceUsed;
  } else if (move.launch) {
    target.state = 'juggle';
    target.airborne = true;
    target.vy = knockback[1] * decay * bossScale;
    target.vx = direction * knockback[0];
  } else if (knockdown) {
    target.state = 'juggle';
    target.airborne = true;
    target.vy = (knockback[1] || -2.5) * (target.juggleCount ? decay : 1) * bossScale;
    target.vx = direction * knockback[0] * (target.def.boss ? 0.6 : 1);
  } else {
    return false;
  }

  return true;
}

function flinch(target, { move, direction, knockback }) {
  const decay = Math.max(0.4, 1 - target.juggleCount * 0.06);
  if (target.airborne || target.state === 'juggle' || target.state === 'down') {
    target.state = 'juggle';
    target.airborne = true;
    target.vy = Math.min(target.vy, -2.6 * decay);
    target.vx = direction * knockback[0] * 0.6;
    return;
  }

  target.state = 'hurt';
  target.stateTime = move.hitstun;
  target.vx = direction * Math.min(knockback[0], target.def?.sways ?? Infinity);
}

// a blow is as heavy as it was struck, whatever its plates take of its harm
const weightOf = (target, move, damage) => (isShed(target) ? move.damage : damage);

export function absorbsHit(target, move, damage) {
  const heavyArmor =
    target.def.armor &&
    !move.launch &&
    weightOf(target, move, damage) < 13 &&
    target.state !== 'juggle' &&
    !target.airborne;
  const { move: own } = target;
  const moveArmor =
    target.state === 'attack' && own && own.armor && target.moveTime < own.startup + own.active;

  return heavyArmor || moveArmor || isSteady(target);
}

export function reactToHit(game, target, reaction) {
  if (target.def?.floats) {
    swayBack(game, target, reaction);
    return;
  }

  releaseToken(game, target);
  if (target.state === 'attack') {
    target.move = null;
    target.hitboxActive = false;
    target.trail.length = 0;
  }

  // one who wades beside the road is too big to be thrown about: a launcher only makes him flinch
  if (target.def?.wades || !launchOrKnock(target, reaction)) {
    flinch(target, reaction);
  }

  if (target.state === 'juggle') {
    letGo(game, { bearer: target, direction: reaction.direction });
    target.juggleCount++;
    if (target.juggleCount > 16 && !reaction.move.launch) {
      target.vy = Math.max(target.vy, 0.5);
    }
  }
}
