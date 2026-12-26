import { BOSS_KITS } from '../../data/enemies/boss-kits/index.js';
import { shake } from '../fx/camera-fx.js';
import { startMove } from '../fighters/actions.js';
import { isHurried } from './beats.js';
import { spotBefore, stonesOf } from './false-naga-bank.js';
import { takeHold } from './false-naga-lean.js';
import { settleTo } from './false-naga-swim.js';
import { blowFlat } from './false-naga-vents.js';
import { stoneSplash } from './false-naga-water.js';

// it lays its neck on the stones before it; in the open pool the water carries it to the same row
export function leanOn(game, boss) {
  takeHold(game, boss);
  settleTo(game, boss, 0, { x: spotBefore(game, boss), row: stonesOf(game, boss).row });
}

// struck down to a mark of the fight it breaks off its rest, but never before all of a hero's blows
// have had their time
const RESTS_AT_LEAST = 60;

export function wakeWhenDue(game, boss, move, time) {
  if (move.answers && time === RESTS_AT_LEAST && isHurried(boss, BOSS_KITS[boss.kind])) {
    startMove(game, boss, move.answers);
  }
}

// from where to either side of it its vents blow over the stones, and where their water is thrown up under them
const BLOWS = { from: 24, up: 7 };
const THROWN_TO = [-50, 50];

export function throwBack(game, boss) {
  const { row } = stonesOf(game, boss);
  for (const aside of THROWN_TO) {
    const direction = Math.sign(aside);
    stoneSplash(game, { x: boss.x + aside, y: row }, { scale: 0.6, vol: 0.4 });
    blowFlat(game, { x: boss.x + direction * BLOWS.from, y: row - BLOWS.up }, direction);
  }

  shake(game, 3, 12);
}
