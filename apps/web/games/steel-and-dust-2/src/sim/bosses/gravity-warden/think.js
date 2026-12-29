import { startMove } from '../../fighters/actions.js';
import { duelOf } from './duel.js';
import { playNext } from './next-move.js';

// he is never idle: a move of his always ends in the next (play.js), so this only ever starts him
export function thinkGravityWarden(game, boss, { kit }) {
  const duel = duelOf(game, boss);
  if (duel.greeted) {
    playNext(game, boss, null);
    return;
  }

  duel.greeted = true;
  startMove(game, boss, kit.greeting);
}
