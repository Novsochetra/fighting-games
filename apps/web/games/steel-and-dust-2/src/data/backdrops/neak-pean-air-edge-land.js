import { frames, loops, movers } from './neak-pean-air-kit.js';
import { farRings, ripples, sunRoad } from './neak-pean-air-edge-water.js';

// the sun on the lake, under the sandbar and whatever else stands out there
export const LAKE_LIGHT = [movers('back', sunRoad(), ripples(), farRings())];

const before = (names, from, wide, y) => ({ frames: names, period: 8, x: from + wide / 2, y });

const smallFish = (name, [from, to], y, { ticks, start }) => ({
  frames: frames(`air-${name}`, 4),
  period: 9,
  alpha: 0.75,
  path: { kind: 'swim', x: [from, to], y, ticks, rest: 80, start },
});

const ring = (x, y, phase) => ({
  frames: [...frames('dress/ed-ring', 6), ...Array(26).fill('air-off')],
  period: 8,
  phase,
  x,
  y,
});

// the stones the land stands on, and the lake's first water beside them, behind the plants
export const LANDS_END = [
  loops('front', before(frames('dress/ed-ditch', 8), -50, 190, 195)),
  movers('front', smallFish('carp-small', [40, 130], 206, { ticks: 440, start: 190 })),
  loops('front', ring(48, 199, 96), before(['dress/ed-land'], -300, 330, 190)),
];
