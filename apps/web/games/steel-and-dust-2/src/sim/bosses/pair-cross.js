import { arenaBounds } from '../fighters/arena-bounds.js';
import { floorSpot } from './pair-ground.js';
import { isFree, springTo } from './pair-state.js';

// a hero crowded into the corner may push it this far off its end
const AT_END = 24;

const byPlace = ({ lead, twin }) => (lead.x <= twin.x ? [lead, twin] : [twin, lead]);

function endsOf(game, pair) {
  const [left, right] = byPlace(pair);
  const { min, max } = arenaBounds(game, left);

  return [
    { lion: left, end: min, across: max },
    { lion: right, end: max, across: min },
  ];
}

// they strike as one: whoever the first of them bowls over, the second goes by
function crossNow(game, ends) {
  const struck = new Set();
  for (const { lion, across } of ends) {
    springTo(game, lion, { move: 'lionCross', spot: floorSpot(game, lion, across) });
    lion.hitTargets = struck;
  }

  return 'landing';
}

const isAway = ({ lion, end }) => isFree(lion) && Math.abs(lion.x - end) > AT_END;

// the first at its end waits there for the other, so that both crouch and leap on the same tick
export function gatherAtEnds(game, pair, order) {
  order.ends ??= endsOf(game, pair);
  for (const { lion, end } of order.ends.filter(isAway)) {
    springTo(game, lion, { move: 'lionBound', spot: floorSpot(game, lion, end) });
  }

  return order.ends.every(({ lion }) => isFree(lion)) ? crossNow(game, order.ends) : 'gather';
}
