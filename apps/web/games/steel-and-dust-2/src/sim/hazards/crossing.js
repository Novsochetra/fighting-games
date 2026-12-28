import { CROSSING } from '../../data/boats-banteay-chhmar.js';
import { heroesOf, inFight, leadHero } from '../coop/heroes.js';
import { carries } from './boat-motion.js';

// what the road asks of a boat that crosses a lake to order (war-boat.js); every answer is the plain
// one on a road without such a boat
export const crossingBoatOf = (game) => (game.boats ?? []).find((boat) => boat.stage);

const isHere = (game, boat) => Boolean(boat) && boat.zone === game.stage.zoneIndex;

export function countCastOffWait(convoy) {
  const boat = convoy.find((one) => one.stage);
  if (boat?.stage === 'moored') {
    boat.waited += 1;
  }
}

export function mayCastOff(game, convoy) {
  const boat = convoy.find((one) => one.stage);
  if (!boat) {
    return true;
  }

  if (boat.stage !== 'moored') {
    return false;
  }

  const all = heroesOf(game)
    .filter(inFight)
    .every((hero) => carries(boat, hero));

  return all || boat.waited > CROSSING.grace;
}

export function stillCrossing(game) {
  const boat = crossingBoatOf(game);

  return isHere(game, boat) && boat.stage !== 'carved';
}

const NOT_YET = new Set(['waiting', 'coming']);

// how far down the road the fight has come: on the crossing it is the boat that counts, not where on
// her deck a hero stands
export function roadReached(game) {
  const boat = crossingBoatOf(game);
  if (!isHere(game, boat) || boat.stage === 'carved') {
    return leadHero(game).x;
  }

  return NOT_YET.has(boat.stage) ? -Infinity : boat.x + boat.width / 2;
}
