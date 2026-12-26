import { keptIn } from '../../fighters/arena-bounds.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { heroNear } from '../../coop/heroes.js';
import { walk } from './movement.js';

// no nearer than this, or he would walk on the spot against the hero
const IN_THE_WAY = 26;

// where a zone keeps its fight inside the picture (`keepsIn`), one who came in from the side goes on
// until he is inside too, whatever distance he would rather keep: true while he does
export function comeIn(game, raider, distance) {
  const { min, max } = keptIn(game);
  if (raider.x >= min && raider.x <= max) {
    return false;
  }

  if (distance <= IN_THE_WAY && onOneLevel(game.terrain, raider, heroNear(game, raider.x))) {
    return false;
  }

  walk(raider, raider.x > max ? -raider.facing : raider.facing, 1);

  return true;
}
