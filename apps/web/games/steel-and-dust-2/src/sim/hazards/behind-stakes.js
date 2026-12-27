import { heroNear } from '../coop/heroes.js';
import { onScreen } from '../fighters/arena-bounds.js';
import { gapOfFriends } from '../fighters/separate.js';
import { nudge, onOneLevel } from '../fighters/terrain-motion.js';
import { missionOf } from '../stage/mission.js';

// quicker than any of them walks
const BACK = 2;
// seven men behind one another
const QUEUE = 300;
const INSIDE = 6;

const offOf = (fence, { x }) => Math.abs(x - fence.x);

const isHeldBy = (fence, side) => (one) =>
  one.side === 'enemy' &&
  one.state !== 'ko' &&
  !one.airborne &&
  Math.sign(one.x - fence.x) === side &&
  offOf(fence, one) < QUEUE;

// where the screen ends close behind the stakes he waits beyond its edge, and walks in again from there
function standBack(game, raider, distance) {
  const isLeaving = onScreen(game, raider.x + distance, INSIDE) !== raider.x + distance;
  // no wall stops one on his way in or out, so none holds him on the spot of the man before him either
  if (raider.entering || isLeaving) {
    Object.assign(raider, { x: raider.x + distance, entering: true });
  } else {
    nudge(game.terrain, raider, distance);
  }

  if (raider.state === 'walk') {
    raider.state = 'idle';
  }
}

// stakes that hold raiders off (`stakesHoldOff` on their mission) would stop all who come up on one spot: on a road
// whose raiders keep apart the next stands behind the first
export function queueBehind(game, fence) {
  const road = missionOf(game);
  if (!road.stakesHoldOff || !road.raidersApart) {
    return;
  }

  const side = Math.sign(fence.x - heroNear(game, fence.x).x) || 1;
  const [first, ...others] = game.fighters
    .filter(isHeldBy(fence, side))
    .sort((one, other) => offOf(fence, one) - offOf(fence, other));
  // one on his way in keeps his place in the line whatever the ground is like beyond the screen's edge
  const isInLine = (one) => one.entering || onOneLevel(game.terrain, first, one);
  let last = first;
  for (const raider of others.filter(isInLine)) {
    const short = gapOfFriends(last, raider, road) - Math.abs(raider.x - last.x);
    if (short > 0) {
      standBack(game, raider, side * Math.min(BACK, short));
    }

    last = raider;
  }
}
