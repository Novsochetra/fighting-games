import { heroNear } from '../../coop/heroes.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { missionOf } from '../../stage/mission.js';
import { walk } from './movement.js';
import { NEAREST_THROW, inLine } from './slinger.js';

// this near over or under him there is nowhere to walk to
const BENEATH = 6;

// on a road of many heights that asks for it (`throwersClimb`), one who throws does not wait for the hero
// where he can never throw at him: too far over or under him he walks on at him, and up the steps in his
// way as he does (climb.js), and from right under his feet he backs off to where he has a throw
export function getInLine(game, raider, { distance }) {
  const { terrain } = game;
  const hero = heroNear(game, raider.x);
  if (!raider.def.ranged || !missionOf(game).throwersClimb || hero.airborne) {
    return false;
  }

  if (!inLine(game, raider)) {
    return distance > BENEATH && walkOn(raider, 1);
  }

  return !onOneLevel(terrain, raider, hero) && distance <= NEAREST_THROW && walkOn(raider, -1);
}

function walkOn(raider, direction) {
  walk(raider, direction, 1);

  return true;
}
