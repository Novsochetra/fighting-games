import { HANGER } from '../../../data/roof-hanger.js';
import { startMove } from '../../fighters/actions.js';
import { roofOver } from '../../stage/roofs.js';
import { STEP_UP, floorBelow, waterAt } from '../../stage/terrain.js';
import { standStill } from './movement.js';

// his brain runs only between blows, so each time it finds him with less health he was sent reeling
function countHurts(fighter) {
  const { ai } = fighter;
  if (fighter.hp < (ai.seenHp ?? fighter.def.hp)) {
    ai.hurts = (ai.hurts ?? 0) + 1;
  }

  ai.seenHp = fighter.hp;
}

// a somersault needs dry road behind him at the height he stands
function canFlip(game, hanger) {
  const back = hanger.x - hanger.facing * HANGER.flip.reach;
  const floor = floorBelow(game.terrain, back, hanger.y - STEP_UP);

  return Math.abs(floor - hanger.y) <= STEP_UP && !waterAt(game.terrain, back);
}

function wayOut(game, hanger, roof) {
  if (roof !== null) {
    return 'hangerRopeAway';
  }

  return canFlip(game, hanger) ? 'hangerFlip' : null;
}

// hurt twice, the Roof Hanger gets out of reach; true once he is on his way
export function tryRopeAway(game, hanger) {
  countHurts(hanger);
  if ((hanger.ai.hurts ?? 0) < HANGER.hurtsBeforeLeaving) {
    return false;
  }

  const roof = roofOver(game.terrain, hanger.x, hanger.y);
  const way = wayOut(game, hanger, roof);
  if (!way) {
    return false;
  }

  hanger.ai.hurts = 0;
  hanger.ropeTop = roof;
  standStill(hanger);
  hanger.vx = 0;

  return startMove(game, hanger, way);
}
