import { heroesOf, inFight } from '../../coop/heroes.js';
import { dropThrough } from '../../fighters/terrain-motion.js';
import { carries, nearestConvoyBoat } from '../../hazards/boat-motion.js';
import { waterAt } from '../../stage/terrain.js';

// he goes while so much of the deck under him is still to pass, time enough to come down on it
const ASTERN = 40;
// as far along the stones as he has a hero to fight up there
const NEAR = 90;

const isFoughtUpThere = (game, boat, { x }) =>
  heroesOf(game).some(
    (hero) => inFight(hero) && !carries(boat, hero) && Math.abs(hero.x - x) < NEAR,
  );

// a raider on stones that stand alone in a lake (`loneStones`), at his post there or not, comes down
// as the heroes' boat leaves him behind: onto its deck, or if he could not go in time into the water,
// as nobody can come back for him and the fight would never be over. With a hero who has stayed up there
// he stays too, however far on the boat is by the time that one goes
export function goesAboard(game, raider) {
  if (!waterAt(game.terrain, raider.x)?.loneStones) {
    return false;
  }

  const boat = nearestConvoyBoat(game, raider.x);
  const isAhead = !boat || carries(boat, raider) || raider.x > boat.x + ASTERN;
  if (isAhead || isFoughtUpThere(game, boat, raider)) {
    return false;
  }

  const isOff = dropThrough(game, raider);
  if (isOff) {
    raider.posted = null;
  }

  return isOff;
}
