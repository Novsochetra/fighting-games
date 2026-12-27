import { FENCE } from '../../data/lake-hazards.js';
import { missionOf } from '../stage/mission.js';
import { fencesIn, isBroken, splinter } from './fences.js';

const KNOCK = 3;
// the middle of the rows that chips fly from
const CHIPS_ROW = 21;
// how long what they stop stands in the wood, so one sees that it came no further
const STICKS = 50;
// its stakes lean out this far at those who shoot from behind it; on the heroes' side they give no cover, or
// a knife thrown at the back of one who stands there would stick in them short of him
const BRACED = 26;

// on a road whose stakes are thick enough (`stakesStopShots`), what raiders fire at a hero sticks in them with
// a knock until they are broken
export function stopAtStakes(game, shot, area) {
  const lean = shot.direction < 0 ? BRACED : 0;
  const reach = { ...area, x: area.x - lean, width: area.width + lean };
  const isAhead = ({ x }) => (x - shot.x) * shot.direction > -FENCE.halfWidth;
  const fence = missionOf(game).stakesStopShots && fencesIn(game, reach).find(isAhead);
  if (!fence) {
    return false;
  }

  Object.assign(shot, { stuckIn: fence, sticks: STICKS });
  fence.shake = KNOCK;
  splinter(game, { ...fence, x: shot.x, y: shot.y + CHIPS_ROW }, 4);
  game.io.sfx('blunt', false, { x: fence.x, vol: 0.5, rate: 1.4 });

  return true;
}

// what is stuck goes with the stakes when they break
export function standInStakes(shot) {
  shot.sticks--;
  shot.dead = shot.sticks <= 0 || isBroken(shot.stuckIn);
}
