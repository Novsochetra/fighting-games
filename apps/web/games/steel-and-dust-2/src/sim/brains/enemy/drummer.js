import { DRUM } from '../../../data/wall-soldiers.js';
import { screenEdges } from '../../fighters/arena-bounds.js';
import { startMove } from '../../fighters/actions.js';
import { ledgeBehind } from './climb.js';
import { standStill, walk } from './movement.js';

const EDGE = 26;
const SLACK = 40;

const cornered = (game, { x, facing }) => {
  const { left, right } = screenEdges(game);

  return facing > 0 ? x <= left + EDGE : x >= right - EDGE;
};

export function thinkDrummer(game, drummer, { distance }) {
  const { ai } = drummer;
  ai.beatIn = (ai.beatIn ?? DRUM.every / 2) - 1;
  if (ai.beatIn <= 0) {
    ai.beatIn = DRUM.every;
    startMove(game, drummer, 'wallBeat');
    return;
  }

  if (distance < DRUM.apart && !cornered(game, drummer) && !ledgeBehind(game.terrain, drummer)) {
    walk(drummer, -1, 1);
  } else if (distance > DRUM.apart + SLACK * 2) {
    walk(drummer, 1, 1);
  } else {
    standStill(drummer);
  }
}
