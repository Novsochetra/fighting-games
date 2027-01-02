import { startMove } from '../../fighters/actions.js';
import { duelOf } from './duel.js';
import { playNext } from './next-move.js';

// he is never idle: a move of his always ends in the next (play.js), so this only ever starts him
export function thinkPrismHunter(game, boss, { kit }) {
  const duel = duelOf(game, boss);
  const wasUp = duel.mirrors.some(({ state }) => state !== 'under');
  if (wasUp) {
    playNext(game, boss, { id: kit.waits });
  } else {
    startMove(game, boss, kit.greeting);
  }
}
