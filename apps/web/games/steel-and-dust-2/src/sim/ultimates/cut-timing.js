import { THOUSAND_CUTS } from '../../data/ultimates/thousand-cuts.js';
import { lastOf } from '../../lib/lists.js';

const { poseTicks, passesAt, passes, windTicks, crossTicks } = THOUSAND_CUTS;
const { releaseAt, leapAt, turnAfter, landAt } = THOUSAND_CUTS;
const LAST_POSE = 8;
const TURN_TICKS = 3;
const [FIRST_TURN, TURNS] = [1, 5];
const [LANDED, LAST_LANDED] = [6, 11];
const LANDED_TICKS = 5;
// the dav lowered at his side after the last cut, as he waits for the cuts to land
export const STILL_FRAME = ['slash1', 4];

// each pass: when he starts winding up, when he crosses, when the cut lands (halfway across) and when
// the next pass takes over
export const PASSES = passes.reduce((list, { sprite, ticks }) => {
  const start = list.length ? lastOf(list).end : passesAt;
  const crossAt = start + windTicks;
  const cutAt = crossAt + crossTicks / 2;
  list.push({ sprite, start, crossAt, cutAt, end: start + ticks });

  return list;
}, []);

export const PASSES_END = lastOf(PASSES).end;

// all is black but the fighters, the copies of light and the cuts, until the cuts land
export const inDark = (time) => time >= passesAt && time < releaseAt;

export function passAt(time) {
  return PASSES.findIndex(({ start, end }) => time >= start && time < end);
}

// winding up on the frame before the strike, crossing on the strike, holding the follow-through
export function passFrame(time) {
  const pass = PASSES[passAt(time)];
  if (!pass) {
    return STILL_FRAME;
  }

  const [strip, strike] = pass.sprite;
  if (time < pass.crossAt) {
    return [strip, strike - 1];
  }

  return [strip, time < pass.crossAt + crossTicks ? strike : strike + 1];
}

function wheelFrame(time) {
  const since = time - leapAt - turnAfter;

  return ['dav_wheel', since < 0 ? 0 : FIRST_TURN + (Math.floor(since / TURN_TICKS) % TURNS)];
}

const landedFrame = (time) => [
  'dav_wheel',
  Math.min(LAST_LANDED, LANDED + Math.floor((time - landAt) / LANDED_TICKS)),
];

// [until this tick, his frame], in order
const FRAMES = [
  [passesAt, (time) => ['ult', Math.min(LAST_POSE, Math.floor(time / poseTicks))]],
  [leapAt, passFrame],
  [landAt, wheelFrame],
  [Infinity, landedFrame],
];

export function cutsFrame(time) {
  return FRAMES.find(([until]) => time < until)[1](time);
}
