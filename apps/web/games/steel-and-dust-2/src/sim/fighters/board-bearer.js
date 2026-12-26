import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';

// ticks of the board rocking still once it is planted
const SETTLES = 5;

// he sets the board down before him, and from this tick it guards him
export function plantBoard(game, fighter) {
  if (!fighter.def?.woodBoard) {
    return;
  }

  const x = fighter.x + fighter.facing * fighter.def.boardAhead;
  fighter.blockFlash = SETTLES;
  addDust(game, { x, y: fighter.y, count: 5 });
  shake(game, 1, 4);
  game.io.sfx('boardKnock', false, { x });
}
