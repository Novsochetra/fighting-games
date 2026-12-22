import { missionOf } from '../../stage/mission.js';
import { comeIn, liftOn, runToward, startOf, stepInHole } from './doorway-steps.js';

const ON_FOOT = new Set(['idle', 'walk', 'run', 'win']);

// the stride that would carry the hero to the doorway ends where its fade into the dark starts
function runToDoorway(game, player, run) {
  const { doorway } = missionOf(game).wayOut;
  const start = startOf(doorway);

  runToward(player, 1);

  if (player.x + player.vx < start) {
    return;
  }

  player.vx = start - player.x;
  Object.assign(run, { phase: 'enter', inDoorway: true, doorway, time: 0 });
}

// into a door's hole the hero steps and fades into the dark
function goIn(_game, player, run) {
  if (stepInHole(player, run, { comingOut: false })) {
    Object.assign(player, { state: 'idle', vx: 0 });
    run.phase = 'gone';
  }
}

const WAY_OUT = {
  through: runToDoorway,
  enter: goIn,
  gone: () => {},
};

// between two roads the hero runs on its own: off the cleared one up its door's steps and in, and
// onto the next one out of that door; one coming in still in the air or mid-blow lands first, and a
// charge only ends when its button is let go, which no one presses now
export function thinkGateRun(game, player) {
  const run = game.gateRun;

  if (player.state === 'charge') {
    player.state = 'idle';
  }

  if (run.way === 'in' && !ON_FOOT.has(player.state)) {
    return;
  }

  const think = run.way === 'in' ? comeIn : WAY_OUT[run.phase];

  think(game, player, run);

  const doorway = run.way === 'in' ? run.doorway : missionOf(game).wayOut.doorway;
  run.lift = liftOn(doorway, player.x);
}
