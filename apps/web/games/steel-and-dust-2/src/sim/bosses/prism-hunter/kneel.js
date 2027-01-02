import { KNEEL, LONG_KNEEL, STRUCK } from '../../../data/enemies/prism-hunter-beats.js';
import { shake } from '../../fx/camera-fx.js';
import { stoneChips } from './chips.js';
import { passes, shareOf } from './duel.js';
import { FADES } from './light.js';
import { atRest, keepInside, standOnFloor } from './place.js';

const GETS_UP = 10;
const REELS = 22;

function kneel(game, boss, act, { sinks, wakes }) {
  const { duel } = boss;
  standOnFloor(game, boss);
  duel.isOpen = act.age >= sinks && act.age < wakes;
  if (act.age < sinks || act.age >= wakes) {
    const isLow = act.age < wakes + GETS_UP;
    duel.pose = isLow ? ['leap', 0] : atRest(duel);
  } else {
    duel.pose = ['kneel', 0];
  }

  if (passes(act, sinks)) {
    stoneChips(game, { x: boss.x + boss.facing * 30, y: boss.y, count: 8, spread: 24, up: 1.6 });
    shake(game, 3, 14);
    game.io.sfx('hunterKneels', false, { x: boss.x });
  }

  if (passes(act, wakes)) {
    game.io.sfx('hunterWakes', false, { x: boss.x });
  }
}

export const playKneel = (game, boss, act) => kneel(game, boss, act, KNEEL);
export const playLongKneel = (game, boss, act) => kneel(game, boss, act, LONG_KNEEL);

export function playStruck(game, boss, act) {
  const { duel } = boss;
  if (act.age < FADES && duel.returned) {
    duel.light = { legs: duel.returned, stage: 'fades', share: 1 - shareOf(act, 0, FADES) };
  }

  if (act.age < REELS) {
    const back = boss.facing * (1 - shareOf(act, 0, REELS)) * 2;
    boss.x = keepInside(duel, boss.x - back);
  }

  kneel(game, boss, act, STRUCK);
  if (passes(act, STRUCK.wakes)) {
    duel.returned = null;
    duel.mirrors.forEach((mirror, i) => {
      mirror.isCracked = duel.roused && i === duel.cracked;
    });
  }
}
