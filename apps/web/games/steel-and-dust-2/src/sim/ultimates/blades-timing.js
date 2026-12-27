import { NIGHT_OF_BLADES } from '../../data/ultimates/night-of-blades.js';
import { lastOf } from '../../lib/lists.js';
import { blowFrame, blowList } from './blow-list.js';

const { rushAt, blows, riseLead, riseTicks, airBlows, hangTicks, diveTicks } = NIGHT_OF_BLADES;
const { slamTicks, chargeTicks, flashes, flashTicks, crossTicks } = NIGHT_OF_BLADES;
const ROLL_TICKS = 3;
const GLOW_TICKS = 8;
const [LAST_GLOW, FIRST_SWING, LAST_SWING, GREAT_CROSS, LAST_FRAME] = [2, 3, 4, 5, 8];
const SWING_TICKS = 2;
const FADE_TICKS = 6;

export const RUSH_BLOWS = blowList(blows, rushAt);
export const RISE_AT = lastOf(RUSH_BLOWS).end;
export const LIFT_AT = RISE_AT + riseLead;
export const AIR_AT = RISE_AT + riseTicks;
export const AIR_BLOWS = blowList(airBlows, AIR_AT);
export const HANG_AT = lastOf(AIR_BLOWS).end;
export const DIVE_AT = HANG_AT + hangTicks;
export const SLAM_AT = DIVE_AT + diveTicks;
export const DARK_AT = SLAM_AT + slamTicks;
export const STORM_AT = DARK_AT + chargeTicks;
export const STEP_AT = STORM_AT + flashes.length * flashTicks;
export const BLAST_AT = STEP_AT + crossTicks;

// all is black but the fighters and the cuts
export const inStorm = (time) => time >= DARK_AT && time < BLAST_AT;

export const flashAt = (time) => Math.floor((time - STORM_AT) / flashTicks);

const stepOf = (since, ticks) => Math.floor(since / ticks);

function riseFrame(time) {
  return time < LIFT_AT
    ? ['violet_rise', 0]
    : ['violet_rise', 3 + (stepOf(time - LIFT_AT, ROLL_TICKS) % 6)];
}

const landedFrame = (time) => ['fang_drop', time < SLAM_AT + ROLL_TICKS ? 6 : 7];
const chargeFrame = (time) => ['blade_dance', Math.min(1, stepOf(time - DARK_AT, ROLL_TICKS))];

function crossFrame(time) {
  const left = BLAST_AT - time;
  if (left <= SWING_TICKS * 2) {
    return ['ult', left > SWING_TICKS ? FIRST_SWING : LAST_SWING];
  }

  return ['ult', Math.min(LAST_GLOW, stepOf(time - STEP_AT, GLOW_TICKS))];
}

const blastFrame = (time) => [
  'ult',
  Math.min(LAST_FRAME, GREAT_CROSS + stepOf(time - BLAST_AT, FADE_TICKS)),
];

// [until this tick, her frame], in order
const FRAMES = [
  [rushAt, () => ['ult', 0]],
  [RISE_AT, (time) => blowFrame(RUSH_BLOWS, time)],
  [AIR_AT, riseFrame],
  [HANG_AT, (time) => blowFrame(AIR_BLOWS, time)],
  [DIVE_AT, (time) => ['fang_drop', Math.min(1, stepOf(time - HANG_AT, ROLL_TICKS))]],
  [SLAM_AT, () => ['fang_drop', 3]],
  [DARK_AT, landedFrame],
  [STORM_AT, chargeFrame],
  [STEP_AT, (time) => flashes[flashAt(time)].sprite],
  [BLAST_AT, crossFrame],
  [Infinity, blastFrame],
];

export function bladesFrame(time) {
  return FRAMES.find(([until]) => time < until)[1](time);
}
