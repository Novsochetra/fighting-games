import { CLAW_AT, HARPOON_AT, STANDS_APART } from '../../../data/enemies/pressure-king-beats.js';
import { KING_AT } from '../../../data/enemies/pressure-king-spots.js';
import { floorBelow, groundAt } from '../../stage/terrain.js';
import { heroNear } from '../../coop/heroes.js';
import { inside } from '../duel-acts.js';

const [CLAW_AHEAD] = KING_AT.clawDown;
const [MUZZLE_AHEAD] = KING_AT.muzzle;
// what no hero on his feet is high enough for: a ledge at least, and no more than a hero's jump
const LEDGE = { low: 32, high: 54, wide: 30 };
// a pace costs him as much as this far off his mark
const PACE_COSTS = 30;
// nearer than this a hero only walks past him
const CLOSE = 6;

export const standsOf = ({ middle }) => [middle - STANDS_APART, middle, middle + STANDS_APART];

export const nearestStand = (duel, x) =>
  standsOf(duel).reduce((best, stand) => (Math.abs(stand - x) < Math.abs(best - x) ? stand : best));

const withinAPace = (duel, x) =>
  standsOf(duel).filter((stand) => Math.abs(stand - x) <= STANDS_APART + 1);

export function facingHero(game, boss) {
  const gap = heroNear(game, boss.x).x - boss.x;

  return Math.abs(gap) > CLOSE ? Math.sign(gap) : boss.facing;
}

const leastOf = (places, costOf) =>
  places.reduce((best, place) => (costOf(place) < costOf(best) ? place : best));

// the claw comes down where the hero is, or as near to there as his stands let it
function placeForClaw(game, { duel, x }) {
  const hero = heroNear(game, x);
  const places = withinAPace(duel, x).flatMap((stand) =>
    [-1, 1].map((facing) => ({ x: stand, facing, strikes: stand + facing * CLAW_AHEAD })),
  );
  const onFloor = places.filter(({ strikes }) => strikes === inside(duel, strikes, CLAW_AT.half));

  return leastOf(
    onFloor,
    (place) =>
      Math.abs(place.strikes - hero.x) + (Math.abs(place.x - x) / STANDS_APART) * PACE_COSTS,
  );
}

// the harpoon is down on its row only so far off: he backs off from one who is near
function placeForHarpoon(game, { duel, x }) {
  const hero = heroNear(game, x);
  const reach = MUZZLE_AHEAD + HARPOON_AT.drops / 2;
  const places = withinAPace(duel, x).map((stand) => ({
    x: stand,
    facing: Math.sign(hero.x - stand) || 1,
  }));

  return leastOf(
    places,
    (place) =>
      Math.max(0, reach - Math.abs(hero.x - place.x)) +
      (Math.abs(place.x - x) / STANDS_APART) * PACE_COSTS,
  );
}

// he runs the whole floor, from the end that has the hero before him
function placeForRun(game, { duel, x }) {
  const hero = heroNear(game, x);
  const ends = withinAPace(duel, x).filter((stand) => stand !== duel.middle);
  const end = leastOf(ends, (stand) => -Math.abs(stand - hero.x));

  return { x: end, facing: Math.sign(duel.middle - end) };
}

const PLACES = {
  kingCrusher: placeForClaw,
  kingHarpoon: placeForHarpoon,
  kingTwoHarpoons: placeForHarpoon,
  kingDrillRun: placeForRun,
  kingFlood: (game, boss) => ({ x: boss.duel.middle, facing: facingHero(game, boss) }),
};

export const placeFor = (game, boss, move) =>
  PLACES[move]?.(game, boss) ?? { x: boss.x, facing: facingHero(game, boss) };

export const floorAt = ({ terrain }, x) => groundAt(terrain, x);

// the floor a hero stands on or is over, a ledge's or the dock's
export const floorUnder = ({ terrain }, { x, y }) => floorBelow(terrain, x, y - 2);

// what stands over the dock for a hero to get up on, out of its water
export function ledgesOf({ terrain }, { left, right }) {
  return terrain.platforms.filter(({ x, y, width }) => {
    const up = groundAt(terrain, x + width / 2) - y;
    const wide = Math.min(right, x + width) - Math.max(left, x);

    return up >= LEDGE.low && up <= LEDGE.high && wide >= LEDGE.wide;
  });
}
