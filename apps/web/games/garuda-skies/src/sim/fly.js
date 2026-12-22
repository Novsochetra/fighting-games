import { TAU, approach, clamp, wrap } from '../lib/scalar.js';
import { add, scale } from '../lib/vectors.js';
import { axesFrom } from '../lib/axes.js';
import { highestPitch, neededClimb, roomOver, steepestDive } from './look-ahead.js';
import { pathOf } from './jet.js';

const GRAVITY = 9.81;
const STEEPEST_BANK = 1.32;
const ROLL_SECONDS = 0.82;
const ROLL_SLIDE = 74;

function steer(jet, { turn }, seconds) {
  const { flight } = jet;
  const target = clamp(turn, -1, 1) * STEEPEST_BANK;
  const wantedRate = clamp((target - jet.bank) * 5.4, -flight.roll, flight.roll);
  jet.bankRate = approach(jet.bankRate, wantedRate, 14, seconds);
  jet.bank += jet.bankRate * seconds;

  const ease = Math.sqrt(flight.cruise / jet.speed);
  const wantedTurn = Math.sin(jet.bank) * flight.turn * ease;
  jet.turnRate = approach(jet.turnRate, wantedTurn, 8, seconds);
  jet.heading = wrap(jet.heading + jet.turnRate * seconds, TAU);
}

function tilt(jet, { pitch }, terrain, seconds) {
  const quickest = jet.flight.climb;
  const wished = Math.max(pitch, steepestDive(jet, terrain));
  const needed = neededClimb(jet, terrain);
  const heldUp = pitch < wished - 0.12 && jet.y - jet.ground < 320;
  jet.pullingUp = needed > Math.max(wished, 0) + 0.03 || heldUp;

  const target = Math.max(Math.min(wished, highestPitch(jet)), Math.min(needed, 1.15));
  const rush = jet.pullingUp ? Math.max(1.35, quickest) : quickest;
  const wantedRate = clamp((target - jet.pitch) * 3.4, -quickest, rush);
  jet.pitchRate = approach(jet.pitchRate, wantedRate, 9, seconds);
  jet.pitch = clamp(jet.pitch + jet.pitchRate * seconds, -1.2, 1.2);
}

function advance(jet, { burner }, seconds) {
  const { flight } = jet;
  const push = burner ? 1 : 0;
  jet.burner = approach(jet.burner, push, burner ? 6 : 3, seconds);
  const idle = 0.68 + Math.max(0, jet.pitch) * 0.2;
  jet.throttle = approach(jet.throttle, burner ? 1 : idle, 4, seconds);

  const target = flight.cruise + jet.burner * flight.burner - Math.sin(jet.pitch) * 52;
  jet.speed = approach(jet.speed, target, burner ? 1.5 : 0.8, seconds);

  const step = scale(pathOf(jet), jet.speed * seconds);
  jet.x += step[0];
  jet.y += step[1];
  jet.z += step[2];
  jet.climbRate = step[1] / Math.max(seconds, 1e-4);
}

// A roll throws the jet aside, fastest in its middle: that is what makes a missile miss.
function spin(jet, seconds) {
  if (jet.rollLeft <= 0) {
    return;
  }

  const [right] = axesFrom(jet.heading, 0, 0);
  const push = Math.sin(jet.rollLeft * Math.PI) * ROLL_SLIDE * jet.rollSide * seconds;
  [jet.x, , jet.z] = add([jet.x, 0, jet.z], scale(right, push));
  jet.rollLeft = Math.max(0, jet.rollLeft - seconds / ROLL_SECONDS);
}

function stayAbove(jet, terrain) {
  jet.ground = terrain.height(jet.x, jet.z);
  jet.overWater = terrain.isWater(jet.x, jet.z);
  const floor = jet.ground + (jet.overWater ? 5 : roomOver(jet.ground) * 0.4);

  if (jet.y < floor) {
    jet.y = floor;
    jet.pitch = Math.max(jet.pitch, 0.06);
  }
}

function feelLoad(jet, seconds) {
  const sideways = (jet.speed * jet.turnRate) / GRAVITY;
  const upward = Math.cos(jet.pitch) + (jet.speed * jet.pitchRate) / GRAVITY;
  const felt = Math.hypot(sideways, upward) * (upward < 0 ? -1 : 1);

  jet.load = approach(jet.load, clamp(felt * 0.5, -4, 9.9), 8, seconds);
}

export function fly(jet, command, terrain, seconds) {
  steer(jet, command, seconds);
  tilt(jet, command, terrain, seconds);
  spin(jet, seconds);
  advance(jet, command, seconds);
  stayAbove(jet, terrain);
  feelLoad(jet, seconds);
}

export function startRoll(jet, side) {
  if (jet.rollLeft > 0) {
    return false;
  }

  jet.rollLeft = 1;
  jet.rollSide = side < 0 ? -1 : 1;

  return true;
}
