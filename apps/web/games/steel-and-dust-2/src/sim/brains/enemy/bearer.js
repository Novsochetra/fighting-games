import { heroNear } from '../../coop/heroes.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { standStill, walk } from './movement.js';

// as near as he comes, with no turn to strike, before he plants his hurdle and waits
const IN_FRONT = 34;

// he comes round behind his hurdle on slow feet: the brain has faced him to the hero already
// (think-enemy.js), and until he has shuffled `slowTurn` ticks he still faces the way he did
function isComingRound(raider) {
  const { ai, def, facing } = raider;
  ai.faces ??= facing;
  ai.turned = ai.faces === facing ? 0 : ai.turned + 1;
  if (ai.turned === 0 || ai.turned >= def.slowTurn) {
    Object.assign(ai, { faces: facing, turned: 0 });
    return false;
  }

  Object.assign(raider, { facing: ai.faces, vx: 0, state: 'walk', walkDirection: 1 });

  return true;
}

// others hang back until it is their turn to strike; he walks on at the hero before them
export function holdTheFront(game, raider, { distance }) {
  if (isComingRound(raider)) {
    return true;
  }

  if (raider.hasToken || !onOneLevel(game.terrain, raider, heroNear(game, raider.x))) {
    return false;
  }

  if (distance > IN_FRONT) {
    walk(raider, 1, 1);
  } else {
    standStill(raider);
  }

  return true;
}
