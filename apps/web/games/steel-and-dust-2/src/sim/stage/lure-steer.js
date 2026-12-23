import { LURE } from '../../data/lure.js';
import { clamp, smoothstep } from '../../lib/math.js';
import { paceAt } from './lure-path.js';

const PULL = 0.067;
const CROWDED = 0.06;
const LIFT = { keeps: 0.92, pull: 0.012, turn: 0.12, most: 1.1 };
// how she is drawn follows her real way a little late: she streams out once she goes faster than the
// first pace and hangs again under the second or as she turns, so neither look comes and goes on one tick
const HEADING = { ease: 0.16, turns: 0.4, streams: 0.6, hangs: 0.3 };

// the pace she would have: her own will toward where she is going, and the more he crowds her the more
// of it is flight
function wantedPace({ x, time }, goal, heroX) {
  const gap = x - heroX;
  const most = paceAt(time);
  const will = clamp((goal.x - x) * PULL, -most, most);
  const shyness = smoothstep((LURE.shy - gap) / (LURE.shy - LURE.near));

  return will + (LURE.flight - will) * shyness + Math.max(0, LURE.near - gap) * CROWDED;
}

function changePace(lure, wanted) {
  lure.vx += clamp((wanted - lure.vx) * LURE.ease, -LURE.turn, LURE.turn);
}

function rise(lure, goalY) {
  const wanted = lure.vy * LIFT.keeps + (goalY - lure.y) * LIFT.pull;
  lure.vy = clamp(lure.vy + clamp(wanted - lure.vy, -LIFT.turn, LIFT.turn), -LIFT.most, LIFT.most);
  lure.y += lure.vy;
}

function turnToHerWay(lure) {
  const isTurning = lure.heading * lure.vx < 0;
  const ease = isTurning ? HEADING.turns : HEADING.ease;
  const least = lure.streams ? HEADING.hangs : HEADING.streams;

  lure.heading += (lure.vx - lure.heading) * ease;
  lure.streams = !isTurning && Math.abs(lure.heading) > least;
}

// she eases after where she would be and slips away from him as he comes near, all in one motion
export function steer(lure, goal, heroX) {
  const before = lure.x;
  changePace(lure, wantedPace(lure, goal, heroX));
  lure.x = Math.max(lure.x + lure.vx, heroX + LURE.least);
  lure.vx = Math.min(lure.x - before, LURE.flight);

  rise(lure, goal.y);
  turnToHerWay(lure);
}

export function goAtPace(lure, wanted) {
  changePace(lure, wanted);
  lure.x += lure.vx;
  turnToHerWay(lure);
}

export function goThrough(lure) {
  goAtPace(lure, LURE.going);
  rise(lure, lure.y);
}
