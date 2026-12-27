import { RUN_SPEED } from '../../../config.js';
import { jump, startMove } from '../../fighters/actions.js';
import { isBroken } from '../../hazards/fences.js';
import { currentZone, missionOf } from '../../stage/mission.js';
import { faceAhead } from '../../stage/terrain.js';
import { smashWall } from '../../stage/way-out.js';
import {
  comeIn,
  leapOver,
  liftOn,
  runOffScreen,
  runToward,
  startOf,
  stepInHole,
} from './doorway-steps.js';

// the hero stops this far short of the closing wall's face, so the heavy blow lands on it
const SMASH_REACH = 18;

const ON_FOOT = new Set(['idle', 'walk', 'run', 'win']);

// a raised deck between the hero and the door (a boss arena's stern, a chimney's base) is too tall
// to walk up, and a thicket (the Ap's court) holds whoever is on foot, so the hero jumps them as a
// player would, or it would run on the spot under them
const HOP = { vy: -6.6 };
const HOP_REACH = 12;
// stakes and thorns hold him from their edge on, and he has to be over their tops by then
const FENCE_REACH = 24;

// a hero already up against the wall, or standing over its picture, backs off to swing at it
function runToWall(game, player, run) {
  const spot = missionOf(game).wayOut.face - SMASH_REACH;
  const off = spot - player.x;

  if (Math.abs(off) > RUN_SPEED) {
    runToward(player, Math.sign(off));
    return;
  }

  player.facing = 1;
  player.vx = 0;
  startMove(game, player, 'K1');
  run.phase = 'smash';
}

// the wall breaks as the blow lands, and the hero runs on once it is over, from wherever the blow
// carried it: a spear's lunge ends a stride further on than a fist's
function smash(game, player, run) {
  if (player.hitboxActive && !game.wallSmashed) {
    smashWall(game);
  }

  if (player.state === 'attack') {
    return;
  }

  if (!game.wallSmashed) {
    smashWall(game);
  }

  Object.assign(run, { phase: 'through', free: true, runUpFrom: player.x });
}

const isFencedOff = ({ fences }, { x }) =>
  fences.some((fence) => fence.low && !isBroken(fence) && fence.x > x && fence.x - x < FENCE_REACH);

// a deck to climb, a thicket, or the edge of a deck high over a basin, where feet stop and he would run
// on the spot
function isHeldUp(game, player, wasAt) {
  const isStuck = Boolean(currentZone(game).flood?.basins) && wasAt === player.x;

  return (
    isStuck || isFencedOff(game, player) || faceAhead(game.terrain, player, 1, HOP_REACH) !== null
  );
}

function hopIfHeldUp(game, player, run) {
  const { wasAt } = run;
  run.wasAt = player.x;
  if (isHeldUp(game, player, wasAt)) {
    jump(game, player, HOP);
  }
}

// the stride that would carry the hero to the doorway ends where its way through starts, where it
// steps into a door's dark or takes off over a fence
function runToDoorway(game, player, run) {
  const { doorway } = missionOf(game).wayOut;
  const start = startOf(doorway);

  if (!player.airborne) {
    hopIfHeldUp(game, player, run);
  }

  runToward(player, 1);

  // one who jumped a deck lands before he steps into the door's dark
  if (player.airborne || player.x + player.vx < start) {
    return;
  }

  player.vx = start - player.x;

  if (doorway.dark) {
    Object.assign(run, { phase: 'enter', inDoorway: true, doorway, time: 0 });
    return;
  }

  leapOver(game, player);
  Object.assign(run, { phase: 'leap', doorway });
}

function stopGone(player, run) {
  Object.assign(player, { state: 'idle', vx: 0 });
  run.phase = 'gone';
}

// into a door's hole the hero steps and fades into the dark
function goIn(_game, player, run) {
  if (stepInHole(player, run, { comingOut: false })) {
    stopGone(player, run);
  }
}

function runOn(game, player, run) {
  if (runOffScreen(game, player)) {
    stopGone(player, run);
  }
}

const WAY_OUT = {
  run: runToWall,
  smash,
  through: runToDoorway,
  enter: goIn,
  leap: runOn,
  gone: () => {},
};

// between two roads the hero runs on its own: off the cleared one up its door's steps and in, or
// by smashing its closing gate open and going through, and onto the next one out of that doorway;
// a hero still in the air or mid-blow lands first, and a charge only ends when its button is let
// go, which no one presses now
export function thinkGateRun(game, player) {
  const run = game.gateRun;

  if (player.state === 'charge') {
    player.state = 'idle';
  }

  const setsOff = run.way === 'in' || run.phase === 'run';

  if (setsOff && !ON_FOOT.has(player.state)) {
    return;
  }

  const think = run.way === 'in' ? comeIn : WAY_OUT[run.phase];

  think(game, player, run);

  const doorway = run.way === 'in' ? run.doorway : missionOf(game).wayOut.doorway;
  run.lift = liftOn(doorway, player.x);
}
