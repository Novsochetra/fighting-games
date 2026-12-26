import { standStill } from '../brains/enemy/movement.js';
import { startMove } from '../fighters/actions.js';
import { beatsOf, isHurried } from './beats.js';
import { isFledFrom } from './false-naga-bank.js';
import { isInOpenPool } from './false-naga-places.js';
import { poolOf, settleTo } from './false-naga-swim.js';
import { BOSS_KITS } from '../../data/enemies/boss-kits/index.js';

// how long it stays where it is: a hero out of its reach is swum after soon
const STAYS = { near: 200, far: 14, reach: 72 };
// struck this much of its health since it was last under the water, it slips away
const SLIPS_AWAY = 0.16;
// with less than this left of its pause it plays its next move where it is
const TOO_LATE = 20;

const isPressed = ({ hp, maxHp, pool }) => (pool.hpUnder ?? hp) - hp > maxHp * SLIPS_AWAY;

// no place of its is nearer to one who has fled to the bank than the open pool
const isAtHim = (game, boss) => isInOpenPool(game, boss.x) && isFledFrom(game, boss);

const isBored = (game, boss, distance) =>
  boss.pool.stood > (distance > STAYS.reach ? STAYS.far : STAYS.near) && !isAtHim(game, boss);

// it takes up its standing anew after anything else it did
function countStanding(game, pool) {
  pool.still = game.tickCount === pool.stoodAt + 1 ? pool.still + 1 : 0;
  pool.stoodAt = game.tickCount;
  pool.stood++;
}

export function pools(boss, { game, distance }) {
  standStill(boss);
  settleTo(game, boss, 0);

  const pool = poolOf(boss);
  countStanding(game, pool);
  if (boss.ai.cooldown < TOO_LATE || isHurried(boss, BOSS_KITS[boss.kind])) {
    return;
  }

  if (isPressed(boss) || isBored(game, boss, distance)) {
    pool.stood = 0;
    beatsOf(boss).swam = true;
    startMove(game, boss, 'deepGlide');
  }
}
