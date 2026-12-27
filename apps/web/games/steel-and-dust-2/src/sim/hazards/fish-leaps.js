import { BOAT, BOAT_KINDS } from '../../data/boats.js';
import { LAKE_LIFE } from '../../data/lake-life.js';
import { LAKE_SPRITES } from '../../data/lake-sprites.js';
import { hashInt } from '../../lib/math.js';
import { leadHero } from '../coop/heroes.js';
import { isConvoy, nearestConvoyBoat } from './boat-motion.js';

const LEAP_SALT = 5300;
const FISH_HALF_WIDTH = LAKE_SPRITES.fish.frameWidth / 2;
const LEAP_TICKS = LAKE_LIFE.leapTicks * 4;
// a fish leaps beside the convoy's lead or rear hull, its middle this far out from the hull's end:
// the gaps between the hulls, at most 44 px, leave a fish no room clear of both, and one whose gap
// closed mid-leap would spring out of a deck. Ahead of the lead hull it leaps clear of the bow wave
const REACH = { lead: [56, 84], rear: [FISH_HALF_WIDTH + 3, 60] };
// a spot is judged only as the leap starts, while the convoy sails on and a raiders' engine boat
// races in this far before the fish is back in the water, the fish riding toward it with its hull
const CONVOY_DRIFT = Math.ceil((BOAT.speed + BOAT.surge) * LEAP_TICKS);
const RAIDER_DRIFT = BOAT.raceSpeed * LEAP_TICKS;
// the piers' art reaches this far out over the lake's ends, where a fish would leap through posts
const PIER_OVERHANG = 20;

// the rear hull's art starts its deck's `deckLeft` columns behind its deck, its stern curling up
// over the water, where a fish close behind would tuck under the curl
function sternOf([rear]) {
  return BOAT_KINDS[rear.kind]?.deckLeft ?? 0;
}

const leapTrait = (period, slot) => hashInt(hashInt(period + LEAP_SALT) + slot) / 4294967296;

function overOpenLake(game, x) {
  const [from, to] = [x - FISH_HALF_WIDTH - PIER_OVERHANG, x + FISH_HALF_WIDTH + PIER_OVERHANG];

  return (game.terrain.water ?? []).some(
    (span) => span.lake && span.from <= from && to + CONVOY_DRIFT <= span.to,
  );
}

const raidersNear = (game, x) =>
  game.boats.some(
    (boat) =>
      !isConvoy(boat) &&
      boat.x - RAIDER_DRIFT - CONVOY_DRIFT < x + FISH_HALF_WIDTH &&
      x - FISH_HALF_WIDTH < boat.x + boat.width + RAIDER_DRIFT + CONVOY_DRIFT,
  );

// the boats of the lake the heroes are at, the only ones a fish leaps by
function convoyNear(game) {
  const nearest = nearestConvoyBoat(game, leadHero(game).x);

  return nearest && !nearest.dry ? convoyNamed(game, nearest.convoy) : [];
}

const convoyNamed = (game, name) =>
  game.boats.filter((boat) => isConvoy(boat) && boat.convoy === name);

export function fishLeapX(game, { lead, reach, convoy: name }) {
  const convoy = convoyNamed(game, name);
  const hull = lead ? convoy[convoy.length - 1] : convoy[0];

  return lead ? hull.x + hull.width + reach : hull.x - reach;
}

function spotBy(convoy, lead, along) {
  const [nearest, furthest] = lead ? REACH.lead : REACH.rear;
  const reach = nearest + along * (furthest - nearest);

  const { convoy: name } = convoy[0];

  return { convoy: name, lead, reach: lead ? reach : reach + sternOf(convoy) };
}

// a leap is open where the fish stays over open lake and clear of every raiders' boat until it is
// back in the water; a period with neither end open, as the convoy lies moored at a pier or a raid
// comes alongside both ends, has no leap
function leapAt(game, period) {
  const convoy = convoyNear(game);
  if (!convoy.length) {
    return { period, open: false };
  }

  const share = leapTrait(period, 0);
  const ends = share < 0.5 ? [false, true] : [true, false];
  const spot = ends
    .map((lead) => spotBy(convoy, lead, (share * 2) % 1))
    .find((one) => {
      const x = fishLeapX(game, one);

      return overOpenLake(game, x) && !raidersNear(game, x);
    });

  const facing = leapTrait(period, 1) < 0.5 ? -1 : 1;

  return spot ? { period, open: true, ...spot, facing } : { period, open: false };
}

// each leap is placed as it starts and pinned to its hull, so the fish rides with that hull to the
// end of the leap whatever the convoy's gaps or the camera do, and a replay places it again the same
export function updateFishLeap(game) {
  const period = Math.floor(game.tickCount / LAKE_LIFE.leapEvery);

  if (game.fishLeap?.period !== period) {
    game.fishLeap = leapAt(game, period);
  }
}
