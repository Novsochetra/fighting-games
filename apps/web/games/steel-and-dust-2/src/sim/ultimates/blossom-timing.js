import { SILENT_BLOSSOM } from '../../data/ultimates/silent-blossom.js';
import { lastOf } from '../../lib/lists.js';

const { goneAt, goneTicks, cuts, passTicks, settleTicks, stillTicks, cutsTicks } = SILENT_BLOSSOM;
const STANCE_TICKS = 6;
const STANCE_LAST = 2;
const [FLICK, FLICK_ENDS] = [3, 5];
const FLICK_TICKS = 4;
const [CROUCHED, RESTING, CALM] = [6, 7, 8];
const CROUCH_TICKS = 5;

export const CUTS_AT = goneAt + goneTicks;

export const BLOSSOM_CUTS = cuts.reduce((list, cut) => {
  const start = list.length ? lastOf(list).end : CUTS_AT;
  list.push({ ...cut, start, end: start + cut.ticks });

  return list;
}, []);

export const PASS_AT = lastOf(BLOSSOM_CUTS).end;
export const SETTLE_AT = PASS_AT + passTicks;
export const STILL_AT = SETTLE_AT + settleTicks;
export const FLICK_AT = STILL_AT + stillTicks;
export const LAND_ALL_AT = FLICK_AT + cutsTicks;

export const cutAt = (time) => BLOSSOM_CUTS.find(({ start, end }) => time >= start && time < end);

export const isGone = (time) => time >= goneAt && time < CUTS_AT;

// only the tree, the moon and the fighters are left
export const inStillness = (time) => time >= STILL_AT && time < LAND_ALL_AT;

const stepOf = (since, ticks) => Math.floor(since / ticks);

const flickFrame = (time) => [
  'ult',
  Math.min(FLICK_ENDS, FLICK + stepOf(time - FLICK_AT, FLICK_TICKS)),
];

const settleFrame = (time) => ['ult', time - SETTLE_AT < CROUCH_TICKS ? CROUCHED : RESTING];

// [until this tick, his frame], in order
const FRAMES = [
  [CUTS_AT, (time) => ['ult', Math.min(STANCE_LAST, stepOf(time, STANCE_TICKS))]],
  [PASS_AT, (time) => cutAt(time).sprite],
  [SETTLE_AT, () => ['moon_slide', 4]],
  [STILL_AT, settleFrame],
  [FLICK_AT, () => ['ult', RESTING]],
  [LAND_ALL_AT, flickFrame],
  [Infinity, () => ['ult', CALM]],
];

export function blossomFrame(time) {
  return FRAMES.find(([until]) => time < until)[1](time);
}
