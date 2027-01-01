import { COIL, HIGH_COIL, LANES, MUZZLE } from '../../../data/enemies/signal-tyrant-beats.js';
import { heroNear } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { fireBolt, wayOfBolt } from '../../hazards/signal-tyrant-bolt.js';
import { passes, shareOf } from './duel.js';
import { lightChips } from './dust.js';
import { faceHero, rowAt, standOnFloor } from './place.js';
import { atRest } from './stand.js';

const KICKS = 12;
const LEAVES = 26;

const muzzleOf = ({ x, y, facing }) => ({ x: x + facing * MUZZLE.ahead, y: y - MUZZLE.up });

function takeAim(game, boss, act) {
  faceHero(game, boss);
  const row = rowAt(game, heroNear(game, boss.x).x);
  act.lane = Math.min(row, rowAt(game, boss.x)) - LANES[act.isHigh ? 'high' : 'low'];
}

function fire(game, boss, act) {
  const from = muzzleOf(boss);
  fireBolt(game, { from, direction: boss.facing, lane: act.lane });
  lightChips(game, { ...from, count: 8, up: 1.4 });
  shake(game, 4, 14);
  game.io.sfx('tyrantFires', false, { x: from.x });
}

export function playShot(game, boss, act) {
  const { duel } = boss;
  act.isHigh ??= act.lane === 'high';
  const beats = act.isHigh ? HIGH_COIL : COIL;
  const { coils, fires } = beats;
  standOnFloor(game, boss);
  if (typeof act.lane === 'string' || act.age < coils[1]) {
    takeAim(game, boss, act);
  }

  if (coils.some((beat) => passes(act, beat))) {
    game.io.sfx('tyrantCoil', false, { x: boss.x });
  }

  if (act.age < fires) {
    duel.pose = ['shot', 0];
    duel.coils = coils.filter((beat) => act.age >= beat).length;
    const from = muzzleOf(boss);
    const way = { from, direction: boss.facing, lane: act.lane };
    duel.line = { points: wayOfBolt(game, way), share: shareOf(act, coils[0], fires) };
    return;
  }

  if (passes(act, fires)) {
    fire(game, boss, act);
  }

  duel.pose = poseAfter(duel, act.age - fires);
}

function poseAfter(duel, since) {
  if (since < KICKS) {
    return ['shot', 1];
  }

  return since < LEAVES ? ['shot', 0] : atRest(duel);
}
