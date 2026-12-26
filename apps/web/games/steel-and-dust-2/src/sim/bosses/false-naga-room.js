import { BOSS_KITS } from '../../data/enemies/boss-kits/index.js';
import { ENEMY_MOVES } from '../../data/enemies/enemy-moves.js';
import { beatsOf, phaseOf } from './beats.js';
import { isFledFrom } from './false-naga-bank.js';
import { isInOpenPool } from './false-naga-places.js';

function restsNext(boss) {
  const state = beatsOf(boss);
  const beats = BOSS_KITS[boss.kind].beats[phaseOf(state)];

  return Boolean(ENEMY_MOVES[beats[state.next % beats.length]].slaps);
}

// till the drones have carried the slabs off (`sockets`), one would hide its head as it rests by the open
// pool: so before the tail slap that leads to a rest it goes behind the stones
export const shunsOpenPool = (game, boss) =>
  !boss.pool?.sockets && restsNext(boss) && !isFledFrom(game, boss);

export const restsHidden = (game, boss) => isInOpenPool(game, boss.x) && shunsOpenPool(game, boss);
