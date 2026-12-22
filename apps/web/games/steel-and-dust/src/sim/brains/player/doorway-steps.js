import { RUN_SPEED } from '../../../config.js';
import { clamp } from '../../../lib/math.js';
import { startRun } from '../../fighters/actions.js';
import { REVEAL_FRAMES } from '../../stage/stage-clear.js';

const PICK_UP = 0.15;
// in a door's black hole the hero takes a few slow steps as it fades into the dark, or out of it,
// across the middle of the hole
export const FADE_TICKS = 30;
const FADE_PACE = 0.3;
const FADE_LEAD = (FADE_PACE * FADE_TICKS) / 2;

const middleOf = ({ left, right }) => (left + right) / 2;

// where the hero's way through a doorway starts, going in or coming out: a few steps short of a
// door's hole's middle, but never short of a narrow hole's edge
export const startOf = (doorway) => Math.max(doorway.left, middleOf(doorway) - FADE_LEAD);

// a turned-round door's steps run right to left, and its foot would give a lift of -0
export function liftOn(doorway, x) {
  const steps = doorway?.steps;

  if (!steps) {
    return 0;
  }

  const { foot, head, rise } = steps;
  const share = clamp((x - foot) / (head - foot), 0, 1);

  return share > 0 ? rise * share : 0;
}

// the hero is handed the controls back on the road, so past the foot of the steps it comes down
export const offSteps = (doorway, x) => (doorway?.steps ? Math.max(x, doorway.steps.foot + 4) : x);

export function runToward(player, direction, pace = RUN_SPEED) {
  player.facing = direction;

  if (player.state !== 'run') {
    startRun(player);
  }

  player.vx += (direction * pace - player.vx) * PICK_UP;
}

// one slow step in a door's hole, fading out going in or in coming out; says when the fade is done
export function stepInHole(player, run, { comingOut }) {
  run.time++;
  const share = Math.min(1, run.time / FADE_TICKS);

  run.alpha = comingOut ? share : 1 - share;
  player.facing = 1;

  if (player.state !== 'run') {
    startRun(player);
  }

  player.vx = FADE_PACE;

  return share === 1;
}

// out of sight while the next road opens out of the wipe, then out of that road's own door and on
// to the spot a road starts on, where the controls are handed over
function leaveCover(run) {
  if (++run.time >= REVEAL_FRAMES) {
    Object.assign(run, { phase: 'emerge', time: 0 });
  }
}

export function comeIn(game, player, run) {
  if (run.phase === 'wait') {
    leaveCover(run);
    return;
  }

  if (run.phase === 'emerge') {
    if (stepInHole(player, run, { comingOut: true })) {
      Object.assign(run, { phase: 'run', inDoorway: false });
    }

    return;
  }

  if (player.x < run.to) {
    runToward(player, 1);
    return;
  }

  player.state = 'idle';
  game.gateRun = null;
}
