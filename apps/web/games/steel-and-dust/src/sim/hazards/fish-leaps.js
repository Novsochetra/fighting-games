import { LAKE_LIFE } from '../../data/lake-life.js';
import { LAKE_SPRITES } from '../../data/lake-sprites.js';
import { hashInt } from '../../lib/math.js';
import { isConvoy } from './boat-motion.js';

const LEAP_SALT = 5300;
const FISH_HALF_WIDTH = LAKE_SPRITES.fish.frameWidth / 2;
// a fish leaps beside the convoy's lead or rear hull, its middle this far out from the hull's end:
// the gaps between the hulls, at most 44 px, leave a fish no room clear of both, and one whose gap
// closed mid-leap would spring out of a deck
const NEAREST = FISH_HALF_WIDTH + 3;
const FURTHEST = 60;

const leapTrait = (period, slot) => hashInt(hashInt(period + LEAP_SALT) + slot) / 4294967296;

function overLake(game, x) {
  return (game.terrain.water ?? []).some(
    (span) => span.lake && span.from <= x - FISH_HALF_WIDTH && x + FISH_HALF_WIDTH <= span.to,
  );
}

export function fishLeapX(game, { lead, reach }) {
  const convoy = game.boats.filter(isConvoy);
  const hull = lead ? convoy[convoy.length - 1] : convoy[0];

  return lead ? hull.x + hull.width + reach : hull.x - reach;
}

// a period with no open lake by either end, as the convoy lies moored at a pier, has no leap
function leapAt(game, period) {
  if (!game.boats.some(isConvoy)) {
    return { period, open: false };
  }

  const share = leapTrait(period, 0);
  const reach = NEAREST + ((share * 2) % 1) * (FURTHEST - NEAREST);
  const ends = share < 0.5 ? [false, true] : [true, false];
  const lead = ends.find((end) => overLake(game, fishLeapX(game, { lead: end, reach })));

  const facing = leapTrait(period, 1) < 0.5 ? -1 : 1;

  return { period, open: lead !== undefined, lead, reach, facing };
}

// each leap is placed as it starts and pinned to its hull, so the fish rides with that hull to the
// end of the leap whatever the convoy's gaps or the camera do, and a replay places it again the same
export function updateFishLeap(game) {
  const period = Math.floor(game.tickCount / LAKE_LIFE.leapEvery);

  if (game.fishLeap?.period !== period) {
    game.fishLeap = leapAt(game, period);
  }
}
