import { THREAD } from '../../../data/enemies/signal-tyrant-beats.js';
import { showHint } from '../../hints.js';
import { hangKnot } from '../../hazards/signal-tyrant-knot.js';
import { releaseWave } from '../../hazards/signal-tyrant-wave.js';
import { passes, shareOf } from './duel.js';
import { lightChips } from './dust.js';
import { keepInside, standOnFloor } from './place.js';
import { atRest } from './stand.js';
import { strideTo } from './stride.js';

// no nearer to the keeper than this, so the knot hangs between them in the heroes' reach
const OFF_KEEPER = 150;
const PACE = 5.5;
export const CLAW = { ahead: 74, up: 66 };
// the knot hangs this far from his claw at most
const KNOT = { share: 0.5, far: 64, up: 27 };
const FROM_FOOT = 16;
const WAVE_LASTS = 190;

export const clawOf = ({ x, y, facing }) => ({ x: x + facing * CLAW.ahead, y: y - CLAW.up });

// he looks at the keeper from where he is, or strides to a place where there is room between them
function standOff(game, boss) {
  const { duel } = boss;
  const { x } = duel.places.keeper;
  const near = boss.x < x ? -1 : 1;
  const fits = keepInside(duel, x + near * OFF_KEEPER) === x + near * OFF_KEEPER;
  const side = fits ? near : -near;
  const isFarOff = side === near && Math.abs(boss.x - x) >= OFF_KEEPER;
  const isWalking = !isFarOff && strideTo(game, boss, x + side * OFF_KEEPER, PACE);
  boss.facing = -Math.sign(boss.x - x) || 1;

  return isWalking;
}

function joinKeeper(game, boss, act) {
  const from = clawOf(boss);
  const { keeper } = boss.duel.places;
  const { share, far, up } = KNOT;
  const gap = keeper.x - from.x;
  const x = from.x + Math.sign(gap) * Math.min(far, Math.abs(gap) * share);
  act.knot = hangKnot(game, { x, y: boss.y - up, boss });
  game.io.sfx('tyrantJoins', false, { x: keeper.x });
  showHint(game, 'tyrantKnot');
}

function sendRings(game, { places: { keeper } }, act) {
  if (!THREAD.rings.some((beat) => passes(act, beat))) {
    return;
  }

  const { foot: x, row: y } = keeper;
  for (const direction of [-1, 1]) {
    releaseWave(game, { x: x + direction * FROM_FOOT, y, direction, lasts: WAVE_LASTS });
  }

  game.io.sfx('tyrantRing', false, { x });
}

function letGo(game, { duel }, act) {
  if (act.knot && !act.knot.dead) {
    lightChips(game, { x: act.knot.x, y: act.knot.y, count: 6 });
    act.knot.dead = true;
  }

  duel.eyes = 0;
}

function pull(game, boss, act) {
  const { duel } = boss;
  duel.pose = ['signal', 1];
  if (passes(act, THREAD.flies)) {
    game.io.sfx('tyrantThreads', false, { x: boss.x });
  }

  if (passes(act, THREAD.joins)) {
    joinKeeper(game, boss, act);
  }

  const share = shareOf(act, THREAD.flies, THREAD.joins);
  duel.threads = { from: clawOf(boss), share, knot: act.knot ?? null };
  duel.eyes = shareOf(act, THREAD.joins, THREAD.eyes);
  sendRings(game, duel, act);
}

export function playThread(game, boss, act) {
  const { duel } = boss;
  standOnFloor(game, boss);
  if (act.age < THREAD.flies) {
    if (!standOff(game, boss)) {
      duel.pose = ['signal', 1];
    } else if (act.age > THREAD.flies - 3) {
      act.age = THREAD.flies - 3;
    }

    return;
  }

  if (act.age < THREAD.lets) {
    pull(game, boss, act);
    return;
  }

  letGo(game, boss, act);
  duel.pose = atRest(duel);
}
