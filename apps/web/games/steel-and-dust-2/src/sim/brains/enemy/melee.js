import { randomBetween } from '../../../lib/math.js';
import { startMove } from '../../fighters/actions.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { heroFaced } from '../../stage/crew.js';
import { ledgeBehind } from './climb.js';
import { keepLine } from './line.js';
import { loiter } from './loiter.js';
import { standStill, walk } from './movement.js';
import { tryTug } from './tug.js';
import { countBlow, mayStrike } from './turns.js';

const LUNGE_RANGE = [40, 72];
const SPACING = [40, 84];

// how often, a tick, a raider just out of reach lunges, unless its type has a chance of its own
const LUNGE = 0.04;

function basicAttack(fighter) {
  return fighter.def.attackMove || (fighter.def.weapon === 'knife' ? 'stab' : 'punch');
}

function tryAttack(game, fighter, distance) {
  const def = fighter.def;
  if (distance <= def.range + 4) {
    startMove(game, fighter, basicAttack(fighter));
    return true;
  }

  const [near, far] = def.lungeRange ?? LUNGE_RANGE;
  const isInReach = distance > near && distance < far;
  if (def.lunge && isInReach && Math.random() < (def.lungeChance ?? LUNGE)) {
    startMove(game, fighter, def.lungeMove || 'lunge');
    return true;
  }

  return false;
}

// a swing at a hero on a bank or a platform above, or on the road below, cannot land
function isReady(game, fighter, playerDown) {
  const hero = heroFaced(game, fighter);

  return (
    fighter.hasToken &&
    fighter.ai.cooldown <= 0 &&
    !playerDown &&
    !hero.airborne &&
    onOneLevel(game.terrain, fighter, hero) &&
    mayStrike(game, fighter)
  );
}

function actsAtOnce(game, fighter, { distance, playerDown }) {
  if (fighter.def.tugMove && tryTug(game, fighter, { playerDown })) {
    return true;
  }

  if (isReady(game, fighter, playerDown) && tryAttack(game, fighter, distance)) {
    countBlow(game, fighter);

    return true;
  }

  const loiters = Boolean(fighter.def.loiters) && !fighter.hasToken && loiter(game, fighter);

  return loiters || keepLine(game, fighter, distance);
}

// a raider holding an attack token closes in; the rest circle at their own distance
export function thinkMelee(game, fighter, { distance, playerDown }) {
  if (actsAtOnce(game, fighter, { distance, playerDown })) {
    return;
  }

  const wanted = fighter.hasToken ? fighter.def.range - 4 : fighter.ai.spacing;
  if (distance > wanted + 6) {
    walk(fighter, 1, 1);
  } else if (distance < wanted - 6 && !ledgeBehind(game.terrain, fighter)) {
    walk(fighter, -1, 0.7);
  } else {
    standStill(fighter);
    if (Math.random() < 0.01) {
      fighter.ai.spacing = randomBetween(...(fighter.def.spacing ?? SPACING));
    }
  }
}
