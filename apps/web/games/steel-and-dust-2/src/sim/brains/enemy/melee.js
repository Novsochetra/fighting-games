import { randomBetween } from '../../../lib/math.js';
import { helperMayStrike, mustWait } from '../../bosses/helpers.js';
import { startMove } from '../../fighters/actions.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { backsToBrink, comesDown, stopsAtBrink } from './brink.js';
import { ledgeBehind } from './climb.js';
import { heroToFight } from './hero-to-fight.js';
import { isBarred, paceBehind } from './in-his-way.js';
import { keepLine } from './line.js';
import { loiter } from './loiter.js';
import { standStill, walk } from './movement.js';
import { freePlace, tradePlaces } from './places.js';
import { tryTug } from './tug.js';
import { countBlow, mayStrike } from './turns.js';

// how far off a raider lunges from, and how far off he circles while he waits his turn
const LUNGE_RANGE = [40, 72];
const SPACING = [40, 84];

// how often, a tick, a raider just out of reach lunges, unless its type has a chance of its own
const LUNGE = 0.04;

const SECOND_MOVE_CHANCE = 0.38;

function basicAttack(fighter) {
  if (fighter.def.secondMove && Math.random() < SECOND_MOVE_CHANCE) {
    return fighter.def.secondMove;
  }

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
export function isReady(game, fighter, playerDown) {
  const hero = heroToFight(game, fighter);

  return (
    helperMayStrike(game, fighter) &&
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

  // from the back of a cart his lunge would go through the man before him
  if (
    isReady(game, fighter, playerDown) &&
    !isBarred(game, fighter) &&
    tryAttack(game, fighter, distance)
  ) {
    countBlow(game, fighter);

    return true;
  }

  const loiters = Boolean(fighter.def.loiters) && !fighter.hasToken && loiter(game, fighter);

  return loiters || keepLine(game, fighter, distance);
}

// one kept off the hero this long in his turn (`ai.turn`, pass-turn.js) walks on right at him, over the edge of the
// step he would else stop on
const PRESSES_IN = 240;

// a raider holding an attack token closes in; the rest circle at their own distance
function wantedGap(game, raider) {
  const { def, ai, hasToken } = raider;
  if (mustWait(game)) {
    return freePlace(game, raider, { wanted: SPACING[1], least: SPACING[0] });
  }

  if (hasToken && ai.turn > PRESSES_IN) {
    return -Infinity;
  }

  if (hasToken) {
    const reach = def.range - 4;
    return freePlace(game, raider, { wanted: reach, least: reach });
  }

  tradePlaces(game, raider);

  return freePlace(game, raider, { wanted: ai.spacing, least: SPACING[0] });
}

// set back by another on his way (fighters/step-round.js)
function isGivingWay({ ai }) {
  if (!ai.givesWay) {
    return false;
  }

  ai.givesWay--;

  return true;
}

const SLACK = 6;

const goesOn = (game, fighter, way) =>
  (way > SLACK || comesDown(game, fighter)) &&
  !isBarred(game, fighter) &&
  !stopsAtBrink(game, fighter, way);

const hasGroundBehind = (game, fighter) =>
  !ledgeBehind(game.terrain, fighter) && !backsToBrink(game, fighter);

export function thinkMelee(game, fighter, { distance, playerDown }) {
  if (actsAtOnce(game, fighter, { distance, playerDown })) {
    return;
  }

  const wanted = wantedGap(game, fighter);

  if (isGivingWay(fighter)) {
    standStill(fighter);
    return;
  }

  if (goesOn(game, fighter, distance - wanted)) {
    walk(fighter, 1, paceBehind(game, fighter));
  } else if (wanted - distance > SLACK && hasGroundBehind(game, fighter)) {
    walk(fighter, -1, 0.7);
  } else {
    standStill(fighter);
    if (Math.random() < 0.01) {
      fighter.ai.spacing = randomBetween(...(fighter.def.spacing ?? SPACING));
    }
  }
}
