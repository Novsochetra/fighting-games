import { BLUE_CYCLONE } from '../../data/ultimates/blue-cyclone.js';
import { lastOf } from '../../lib/lists.js';
import { blowFrame, blowList } from './blow-list.js';

const { throwAt, windTicks, outTicks, turnTicks, backTicks, catchTicks } = BLUE_CYCLONE;
const { blows, riseLead, riseTicks, airBlows } = BLUE_CYCLONE;
const { hangTicks, diveTicks, slamTicks, chargeTicks, cycloneTicks } = BLUE_CYCLONE;
const ROLL_TICKS = 3;
const TURN_TICKS = 2;
const CHARGE_FRAME_TICKS = 2;
const [FIRST_TURN, TURNS] = [2, 6];
const SWING_TICKS = 2;
const LAST_SWING_TICKS = 20;

export const FLY_AT = throwAt + windTicks;
export const TURN_AT = FLY_AT + outTicks;
export const BACK_AT = TURN_AT + turnTicks;
export const CATCH_AT = BACK_AT + backTicks;
export const CYCLONE_BLOWS = blowList(blows, CATCH_AT + catchTicks);
export const RISE_AT = lastOf(CYCLONE_BLOWS).end;
export const LIFT_AT = RISE_AT + riseLead;
export const AIR_AT = RISE_AT + riseTicks;
export const AIR_BLOWS = blowList(airBlows, AIR_AT);
export const HANG_AT = lastOf(AIR_BLOWS).end;
export const DIVE_AT = HANG_AT + hangTicks;
export const SLAM_AT = DIVE_AT + diveTicks;
export const DARK_AT = SLAM_AT + slamTicks;
export const CYCLONE_AT = DARK_AT + chargeTicks;
export const BLAST_AT = CYCLONE_AT + cycloneTicks;

// all is black but the fighters and the fire
export const inCyclone = (time) => time >= DARK_AT && time < BLAST_AT;

const stepOf = (since, ticks) => Math.floor(since / ticks);

// his arm follows through as it leaves his hand, then he stays low with the hand open for it
const throwFrame = (time) => ['chain_throw', 2 + Math.min(2, stepOf(time - FLY_AT, ROLL_TICKS))];

function riseFrame(time) {
  return time < LIFT_AT
    ? ['chain_lift', time < LIFT_AT - 1 ? 0 : 1]
    : ['chain_lift', 2 + Math.min(3, stepOf(time - LIFT_AT, ROLL_TICKS))];
}

const chargeFrame = (time) => [
  'blue_flame',
  Math.min(6, stepOf(time - DARK_AT, CHARGE_FRAME_TICKS)),
];

const whirlFrame = (time) => [
  'nunchaku_storm',
  FIRST_TURN + (stepOf(time - CYCLONE_AT, TURN_TICKS) % TURNS),
];

// he rolls over once, then winds up with both sticks alight
const climbFrame = (time) => ['chain_slam', Math.min(3, stepOf(time - HANG_AT, ROLL_TICKS))];

const landedFrame = (time) => ['chain_slam', 4 + Math.min(3, stepOf(time - SLAM_AT, SWING_TICKS))];

function blastFrame(time) {
  const since = time - BLAST_AT;

  return ['chain_last', since < LAST_SWING_TICKS ? Math.min(1, stepOf(since, ROLL_TICKS)) : 2];
}

// [until this tick, his frame], in order
const FRAMES = [
  [throwAt, () => ['ult', 0]],
  [FLY_AT, (time) => ['chain_throw', stepOf(time - throwAt, ROLL_TICKS)]],
  [CATCH_AT, throwFrame],
  [CATCH_AT + catchTicks, (time) => ['chain_catch', stepOf(time - CATCH_AT, SWING_TICKS)]],
  [RISE_AT, (time) => blowFrame(CYCLONE_BLOWS, time)],
  [AIR_AT, riseFrame],
  [HANG_AT, (time) => blowFrame(AIR_BLOWS, time)],
  [DIVE_AT, climbFrame],
  [SLAM_AT, () => ['chain_slam', 3]],
  [DARK_AT, landedFrame],
  [CYCLONE_AT, chargeFrame],
  [BLAST_AT, whirlFrame],
  [Infinity, blastFrame],
];

export function cycloneFrame(time) {
  return FRAMES.find(([until]) => time < until)[1](time);
}
