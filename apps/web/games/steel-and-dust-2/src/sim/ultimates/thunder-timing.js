import { WRATH_OF_THUNDER } from '../../data/ultimates/wrath-of-thunder.js';
import { lastOf } from '../../lib/lists.js';

const { dashAt, dashTicks, blows, riseLead, riseTicks, shadows, shadowEvery } = WRATH_OF_THUNDER;
const { rolls, rollTicks, hangTicks, diveTicks, slamTicks, darkTicks } = WRATH_OF_THUNDER;
const TURN_TICKS = 3;
const SPIN_FRAMES = 6;
const ROLL_FRAMES = 3;
const [PLANTED, SLAMMING, SLAMMED] = [0, 7, 8].map((frame) => ['ult', frame]);
const HANGING = ['falling_thunder', 3];

export const THUNDER_BLOWS = blows.reduce((list, blow) => {
  const start = list.length ? lastOf(list).end : dashAt + dashTicks;
  list.push({ ...blow, start, strikeAt: start + blow.lead, end: start + blow.ticks });

  return list;
}, []);

export const RISE_AT = lastOf(THUNDER_BLOWS).end;
export const LIFT_AT = RISE_AT + riseLead;
export const SPIN_AT = RISE_AT + riseTicks;
export const ROLL_AT = SPIN_AT + shadows.length * shadowEvery;
export const HANG_AT = ROLL_AT + rolls * rollTicks;
export const DIVE_AT = HANG_AT + hangTicks;
export const SLAM_AT = DIVE_AT + diveTicks;
export const DARK_AT = SLAM_AT + slamTicks;
export const WRATH_AT = DARK_AT + darkTicks;

export const thunderBlowAt = (time) =>
  THUNDER_BLOWS.find(({ start, end }) => time >= start && time < end);

// all is black but the fighters and the thunderbolt
export const inThunder = (time) => time >= DARK_AT && time < WRATH_AT;

function blowFrame(time) {
  const { from, sprite, strikeAt } = thunderBlowAt(time);

  return time < strikeAt ? from : sprite;
}

function riseFrame(time) {
  if (time < LIFT_AT) {
    return ['rising_dragon', 0];
  }

  return ['rising_dragon', time < LIFT_AT + riseLead ? 2 : 3];
}

const turning = (since, frames) => Math.floor(since / TURN_TICKS) % frames;

// [until this tick, his frame], in order
const FRAMES = [
  [dashAt, () => PLANTED],
  [dashAt + dashTicks, () => ['thunder_lance', 2]],
  [RISE_AT, blowFrame],
  [SPIN_AT, riseFrame],
  [ROLL_AT, (time) => ['sky_spin', 1 + turning(time - SPIN_AT, SPIN_FRAMES)]],
  [HANG_AT, (time) => ['thunder_roll', turning(time - ROLL_AT, ROLL_FRAMES)]],
  [SLAM_AT, () => HANGING],
  [DARK_AT, () => SLAMMING],
  [Infinity, () => SLAMMED],
];

export function thunderFrame(time) {
  return FRAMES.find(([until]) => time < until)[1](time);
}
