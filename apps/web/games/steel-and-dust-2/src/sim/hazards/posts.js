import { GROUND_Y } from '../../config.js';
import { heroNear } from '../coop/heroes.js';
import { BOAT_KINDS } from '../../data/boats.js';
import { clamp } from '../../lib/math.js';
import { GRAVITY } from '../fighters/physics.js';
import { dropThrough } from '../fighters/terrain-motion.js';
import { burstGrit } from '../fx/grit-fx.js';
import { soilOf } from '../fx/soil.js';
import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { currentZone, missionOf } from '../stage/mission.js';
import { spawnRaiderAt } from '../stage/spawn-enemy.js';
import { platformUnder, waterAt } from '../stage/terrain.js';
import { nearestConvoyBoat, standsAboard } from './boat-motion.js';
import { strikeAsHeLands } from './leap-down.js';

const LEAP_VY = -2.8;
// the furthest he throws himself, a tick, and how far in from the deck's ends he comes down
const MOST_VX = 2.3;
const LAND_IN = 14;
// a hero up on the perch with him, this near, is fought there
const NEAR = 110;

// raiders posted on a perch over a lake's lane (`posted`: { kind, at, rise }) stand up there from the
// moment the zone begins, seen from far off, and leap down onto the ferry as it comes by under them
export function postRaiders(game, zone) {
  for (const { kind, at, rise } of zone.posted ?? []) {
    const raider = spawnRaiderAt(game, kind, { x: zone.left + at, y: GROUND_Y - rise });
    raider.post = { leaptWith: null };
  }
}

// one still up on his perch is not in the fight yet, so he never holds back the next wave
export const isPosted = ({ post, state }) => post?.leaptWith === null && state !== 'ko';

const ticksToFall = (height) =>
  (-LEAP_VY + Math.sqrt(LEAP_VY * LEAP_VY + 2 * GRAVITY * height)) / GRAVITY;

const paceUnder = (deck) => (deck.sailing ? (BOAT_KINDS[deck.kind].speed ?? 0) : 0);

// how fast he must throw himself to come down by the hero on the deck, which sails on meanwhile
function leapSpeed(raider, deck, heroX) {
  const ticks = ticksToFall(deck.y - raider.y);
  const sails = paceUnder(deck) * ticks;
  const spot = clamp(heroX, deck.x + LAND_IN, deck.x + deck.width - LAND_IN);

  return (spot + sails - raider.x) / ticks;
}

function leapDown(game, raider, vx) {
  const { debris } = PAINTED_THEMES[missionOf(game).theme];

  Object.assign(raider, { airborne: true, state: 'air', vx, vy: LEAP_VY, dropping: true });
  Object.assign(raider.post, { leaptWith: raider.hp, perch: raider.y });
  burstGrit(game, { x: raider.x, y: raider.y, colors: debris, dust: soilOf(game) });
  game.io.sfx('perchLeap', false, { x: raider.x });
}

const isAboard = (game, raider) => game.boats.some((boat) => standsAboard(boat, raider));

const sharesPerch = (raider, hero) =>
  !hero.airborne && hero.y <= raider.y && Math.abs(hero.x - raider.x) < NEAR;

// he waits for the deck to come by under him; one it has left behind (a hero kept him up there) throws
// himself after it all the same, and the canal has him
function keepWatch(game, raider) {
  const deck = nearestConvoyBoat(game, raider.x);
  if (!deck) {
    raider.post = null;
    return;
  }

  const hero = heroNear(game, raider.x);
  const vx = leapSpeed(raider, deck, hero.x);
  const isPassed = deck.x > raider.x + deck.width;
  if (isPassed || Math.abs(vx) <= MOST_VX) {
    leapDown(game, raider, clamp(vx, -MOST_VX, MOST_VX));
  }
}

// knocked out of his leap he gets up to fight like any other; one who came down on his perch again
// leaps once more from there
function comeDown(game, raider) {
  const { leaptWith, perch } = raider.post;
  const wasStruck = raider.hp < leaptWith;
  if (!wasStruck && !strikeAsHeLands(game, raider)) {
    return;
  }

  // the ferry's canopy is higher than a low perch, and whoever is on it has come down all the same
  const isStillUp = !wasStruck && raider.y <= perch && !isAboard(game, raider);
  Object.assign(raider, { post: isStillUp ? { leaptWith: null } : null, dropping: false });
}

// a raider who hops up on a perch by himself has no way down to a deck that sails on without him, and
// would hold the zone shut for good, so he keeps watch up there like one posted
const isLeftUp = (game, raider) =>
  Boolean(currentZone(game)?.posted && waterAt(game.terrain, raider.x)?.lake) &&
  platformUnder(game.terrain, raider.x, raider.y) !== null &&
  !isAboard(game, raider);

const boatUnder = (game, { x, y }) =>
  game.boats.some(
    (boat) => boat.y > y && x > boat.x + LAND_IN && x < boat.x + boat.width - LAND_IN,
  );

// down onto a boat that lies under him, on at the ferry's own pace, which the raiders' boats keep to
function dropAboard(game, raider) {
  const deck = nearestConvoyBoat(game, raider.x);
  if (!deck || !boatUnder(game, raider) || !dropThrough(game, raider)) {
    return false;
  }

  raider.vx = paceUnder(deck);

  return true;
}

// runs before his own brain; true while his post still holds him, or the leap off it does, and false
// while a hero is up there with him to be fought
export function holdPost(game, raider) {
  if (!raider.post && isLeftUp(game, raider)) {
    if (dropAboard(game, raider)) {
      return true;
    }

    raider.post = { leaptWith: null };
  }

  const hero = raider.post && heroNear(game, raider.x);
  if (!hero || (isPosted(raider) && sharesPerch(raider, hero))) {
    return false;
  }

  raider.facing = hero.x >= raider.x ? 1 : -1;
  if (isPosted(raider)) {
    keepWatch(game, raider);
  } else {
    comeDown(game, raider);
  }

  return true;
}
