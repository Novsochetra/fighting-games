import { BOSS_KITS } from '../../../data/enemies/boss-kits/index.js';
import { startMove } from '../../fighters/actions.js';
import { duelOf } from './duel.js';
import { playNext } from './next-move.js';

// he is never idle: a move of his always ends in the next (play.js), so this only ever starts him
export function thinkHiveTitan(game, boss) {
  const duel = duelOf(game, boss);
  if (!duel.greeted) {
    duel.greeted = true;
    startMove(game, boss, BOSS_KITS[boss.kind].greeting);

    return;
  }

  playNext(game, boss, null);
}
