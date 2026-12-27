import { CRIMSON_STORM } from '../../data/ultimates/crimson-storm.js';
import { lastOf } from '../../lib/lists.js';

const { throwAt, flight, haulTicks, blows, crossings, crossTicks } = CRIMSON_STORM;
const { kneelTicks, riseTicks, fallAfter, winAfter, whirlTicks } = CRIMSON_STORM;
const WHIRL_FRAMES = 5;
const [ZIP, SWUNG, KNEELING, RISEN] = [5, 6, 7, 8].map((frame) => ['ult', frame]);
const WIN_TICKS = 8;

const ticksOf = (list) => list.reduce((sum, ticks) => sum + ticks, 0);

export const HAUL_AT = throwAt + ticksOf(flight.map(([, ticks]) => ticks));
export const BITE_AT = HAUL_AT - lastOf(flight)[1];
export const HAULED_AT = HAUL_AT + haulTicks;

export const STORM_BLOWS = blows.reduce((list, blow) => {
  const start = list.length ? lastOf(list).end : HAULED_AT;
  list.push({ ...blow, start, strikeAt: start + blow.lead, end: start + blow.ticks });

  return list;
}, []);

export const CROSS_AT = lastOf(STORM_BLOWS).end;
export const KNEEL_AT = CROSS_AT + crossings.length * crossTicks;
export const CUT_AT = KNEEL_AT + kneelTicks + riseTicks;
export const FALL_AT = CUT_AT + fallAfter;
const WIN_AT = FALL_AT + winAfter;

export const stormBlowAt = (time) =>
  STORM_BLOWS.find(({ start, end }) => time >= start && time < end);

export const crossingAt = (time) => Math.floor((time - CROSS_AT) / crossTicks);

export const whirlFrame = (time) => Math.floor(time / whirlTicks) % WHIRL_FRAMES;

// he crosses the screen's own edges, so it must not follow him
export const holdsScreen = (time) => time >= CROSS_AT && time < FALL_AT;

// nobody but the cuts move while the screen is crimson
export const inReckoning = (time) => time >= CUT_AT && time < FALL_AT;

function flightFrame(time) {
  let left = time - throwAt;
  const step = flight.find(([, ticks]) => (left -= ticks) < 0);

  return ['hook_pull', step[0]];
}

function blowFrame(time) {
  const { from, sprite, strikeAt } = stormBlowAt(time);

  return time < strikeAt ? from : sprite;
}

function crossFrame(time) {
  const since = (time - CROSS_AT) % crossTicks;

  return since < crossTicks / 2 ? ZIP : SWUNG;
}

// [until this tick, his frame], in order
const FRAMES = [
  [throwAt, (time) => ['ult', whirlFrame(time)]],
  [HAUL_AT, flightFrame],
  [HAULED_AT, () => ZIP],
  [CROSS_AT, blowFrame],
  [KNEEL_AT, crossFrame],
  [KNEEL_AT + kneelTicks, () => KNEELING],
  [WIN_AT, () => RISEN],
  [Infinity, (time) => ['win', Math.min(2, Math.floor((time - WIN_AT) / WIN_TICKS))]],
];

export function stormFrame(time) {
  return FRAMES.find(([until]) => time < until)[1](time);
}
