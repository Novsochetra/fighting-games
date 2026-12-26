import { SHADOW_CREW } from '../../data/ultimates/shadow-crew.js';
import { lastOf } from '../../lib/lists.js';

const { rushAt, zipTicks, windTicks, blows, crew, crewEvery } = SHADOW_CREW;
const { riseTicks, hangTicks, diveTicks, winAfter } = SHADOW_CREW;
const ZIP_FRAME = ['dash', 1];
const CREW_LEAD = 12;
const SPIN_FRAMES = [2, 3, 4, 5];
const SPIN_TICKS = 3;
const FIRST_KICK_TICKS = 8;

export const CREW_BLOWS = blows.reduce((list, { sprite, ticks }) => {
  const start = list.length ? lastOf(list).end : rushAt;
  list.push({ sprite, start, strikeAt: start + zipTicks + windTicks, end: start + ticks });

  return list;
}, []);

export const SPIN_AT = lastOf(CREW_BLOWS).end;
export const crewStrikeAt = (index) => SPIN_AT + CREW_LEAD + index * crewEvery;
export const KICK_UP_AT = crewStrikeAt(crew.length) + 2;
export const DIVE_AT = KICK_UP_AT + riseTicks + hangTicks;
export const LAND_AT = DIVE_AT + diveTicks;
// he stands still in the black on the landing's tick (his hitstop), so the wave comes right after it
export const WAVE_AT = LAND_AT + 2;
const WIN_AT = WAVE_AT + winAfter;

export const crewBlowAt = (time) =>
  CREW_BLOWS.find(({ start, end }) => time >= start && time < end);

function rushFrame(time) {
  const { sprite, start, strikeAt } = crewBlowAt(time);
  if (time < start + zipTicks) {
    return ZIP_FRAME;
  }

  return [sprite[0], time < strikeAt ? sprite[1] - 1 : sprite[1]];
}

function airFrame(time) {
  if (time < KICK_UP_AT + FIRST_KICK_TICKS) {
    return ['rising_dragon', 2];
  }

  if (time < KICK_UP_AT + riseTicks) {
    return ['air_rising_cut', 2];
  }

  return ['meteor_slash', time < DIVE_AT ? 1 : 2];
}

function winFrame(time) {
  const since = time - WIN_AT;

  return ['win', Math.min(3, Math.floor(since / 8))];
}

// [until this tick, his frame], in order
const FRAMES = [
  [rushAt, (time) => ['slash1', time < rushAt - 4 ? 0 : 1]],
  [SPIN_AT, rushFrame],
  [KICK_UP_AT, (time) => ['ult', SPIN_FRAMES[Math.floor(time / SPIN_TICKS) % SPIN_FRAMES.length]]],
  [LAND_AT, airFrame],
  [WAVE_AT, () => ['meteor_slash', 3]],
  [WIN_AT, () => ['plunge', 2]],
  [Infinity, winFrame],
];

export function crewFrame(time) {
  return FRAMES.find(([until]) => time < until)[1](time);
}

export const inBlack = (time) => time >= LAND_AT && time < WAVE_AT;

export function crewLift(time) {
  const { riseHeight } = SHADOW_CREW;
  if (time <= KICK_UP_AT || time >= LAND_AT) {
    return 0;
  }

  if (time < DIVE_AT) {
    const left = 1 - Math.min(1, (time - KICK_UP_AT) / riseTicks);

    return riseHeight * (1 - left * left);
  }

  return riseHeight * (1 - (time - DIVE_AT) / diveTicks);
}
