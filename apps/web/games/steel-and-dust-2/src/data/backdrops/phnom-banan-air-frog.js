import { held } from './phnom-banan-air-kit.js';

const BEAT = 8;
const HOP = 3;
// beats it sits between two hops, and how many of them it needs to turn round after one
const SITS = 34;
const TURNS = 9;
const HALF_LEAP = 6;

const sitting = (kind, before, beats, after) => [
  ...held('air-off', before),
  ...held(`dress/${kind}-0`, beats),
  ...held('air-off', after),
];

// a frog on the ground at `near` that hops to the ground at `far`, sits, turns round and hops back;
// `leaps` are its pictures in the air. Still for most of the time
export function hopper(kind, [near, far], { leaps = [1, 2, 1], start = 0 } = {}) {
  const leg = SITS + HOP;
  const cycle = leg * 2;
  const every = cycle * BEAT;
  const sit = ([x, foot], flip, [from, beats]) => ({
    frames: sitting(kind, from, beats, cycle - from - beats),
    period: BEAT,
    phase: start,
    x,
    foot,
    flip,
  });
  const hop = ([fromX, fromFoot], [toX, toFoot], beat) => ({
    frames: leaps.map((pose) => `dress/${kind}-${pose}`),
    path: {
      kind: 'leap',
      from: [fromX, fromFoot - HALF_LEAP],
      to: [toX, toFoot - HALF_LEAP],
      height: 9,
      ticks: HOP * BEAT,
      every,
      start: every + start - beat * BEAT,
    },
  });

  const back = far[0] < near[0];

  return {
    sits: [
      sit(near, !back, [0, TURNS]),
      sit(near, back, [TURNS, SITS - TURNS]),
      sit(far, back, [leg, TURNS]),
      sit(far, !back, [leg + TURNS, SITS - TURNS]),
    ],
    hops: [hop(near, far, SITS), hop(far, near, leg + SITS)],
  };
}
