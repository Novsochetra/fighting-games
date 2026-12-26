import { FENCE } from '../../../data/lake-hazards.js';
import { isBroken } from '../../hazards/fences.js';
import { letsRaidersBy, sharesFloor } from '../../hazards/stakes-hold.js';
import { isResting, leap } from './hop.js';

const LOOKAHEAD = 14;
const LAND_IN = 10;

const isAhead = (raider, { x }) => {
  const gap = (x - raider.x) * raider.facing;

  return gap > 0 && gap <= FENCE.halfWidth + LOOKAHEAD;
};

// where the hero has to break stakes down, a raider walking at them hops over what his own side set up
export function overStakes(game, raider) {
  if (raider.state !== 'walk' || raider.walkDirection <= 0 || isResting(raider)) {
    return false;
  }

  const stakes = game.fences.find(
    (fence) =>
      letsRaidersBy(fence) &&
      !isBroken(fence) &&
      isAhead(raider, fence) &&
      sharesFloor(game, fence, raider),
  );
  if (stakes) {
    leap(game, raider, stakes.x + raider.facing * (FENCE.halfWidth + LAND_IN));
  }

  return Boolean(stakes);
}
