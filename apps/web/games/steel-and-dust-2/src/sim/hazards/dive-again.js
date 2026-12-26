import { SURFACE } from '../../data/ambush.js';
import { heroNear } from '../coop/heroes.js';
import { onScreen } from '../fighters/arena-bounds.js';
import { missionOf } from '../stage/mission.js';
import { goUnder } from './go-under.js';
import { landingBeside } from './water-spots.js';

const SEARCH = 120;
const STEP = 4;

function wayUp(game, x) {
  const heroX = heroNear(game, x).x;
  for (let step = 0; step <= SEARCH; step += STEP) {
    for (const spot of [x + step, x - step]) {
      if (
        onScreen(game, spot, SURFACE.margin) === spot &&
        landingBeside(game.terrain, spot, heroX)
      ) {
        return spot;
      }
    }
  }

  return null;
}

// on a road that asks (`crew.divesAgain`) deep water is no end for a raider at home in it: he goes under
// to wait again. False for anyone else, and where there is no way up for him
export function diveAgain(game, raider) {
  const under = missionOf(game).crew?.divesAgain;
  if (!under || !raider.def.dives || raider.state === 'ko' || raider.hp <= 0) {
    return false;
  }

  const x = wayUp(game, raider.x);
  if (x === null) {
    return false;
  }

  raider.removed = true;
  goUnder(game, x, { kind: raider.kind, time: SURFACE.warn - under, hp: raider.hp });

  return true;
}
