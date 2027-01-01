import { REST, SLIP, STRUCK } from '../../../data/enemies/signal-tyrant-beats.js';
import { shake } from '../../fx/camera-fx.js';
import { passes } from './duel.js';
import { chips, pound } from './dust.js';
import { glideTo, keepInside, standOnFloor } from './place.js';
import { atRest } from './stand.js';

const REELS = 14;
const GETS_UP = 14;

function slump(game, boss, act, { sinks, wakes, pose }) {
  const { duel } = boss;
  standOnFloor(game, boss);
  duel.steams = act.age > sinks && act.age < wakes;
  if (act.age < wakes) {
    duel.pose = pose;
  } else {
    duel.pose = act.age < wakes + GETS_UP ? ['rest', 1] : atRest(duel);
  }

  if (passes(act, sinks)) {
    chips(game, { x: boss.x, y: boss.y, count: 8, spread: 40, up: 1.6 });
    shake(game, 3, 14);
    game.io.sfx('tyrantSlumps', false, { x: boss.x });
  }

  if (passes(act, wakes)) {
    game.io.sfx('tyrantWakes', false, { x: boss.x });
  }
}

export const playRest = (game, boss, act) => slump(game, boss, act, { ...REST, pose: ['rest', 0] });

export function playStruck(game, boss, act) {
  if (act.age >= REELS) {
    slump(game, boss, act, { sinks: REELS + 4, wakes: STRUCK.wakes, pose: ['rest', 0] });
    return;
  }

  const { duel } = boss;
  duel.pose = ['hurt', 0];
  const x = keepInside(duel, boss.x - boss.facing * 20);
  glideTo(boss, { x }, { share: 0.16, most: 4 });
  standOnFloor(game, boss);
}

// the slab goes down under him: he lies on its low end till it turns back
export function playSlip(game, boss, act) {
  const { duel } = boss;
  const { side } = duel.slab;
  if (act.age < SLIP.slides) {
    boss.x += side * 1.4;
    boss.facing = -side;
  }

  slump(game, boss, act, { sinks: SLIP.slides, wakes: SLIP.wakes, pose: ['leap', 3] });
  if (passes(act, 1)) {
    pound(game, { x: boss.x + side * 30, floor: boss.y }, { half: 20, force: 5 });
    game.io.sfx('tyrantTips', false, { x: boss.x });
  }
}
