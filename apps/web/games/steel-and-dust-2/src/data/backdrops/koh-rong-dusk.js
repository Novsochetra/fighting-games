import { glowSteps, lights, seaGlow, sprite } from './koh-rong-lights.js';

const shaft = (name, at, alpha, pulse) => ({ ...sprite(name, at, alpha), pulse });

const SHAFTS = lights([
  shaft('shaft-a', [400, 92], 0.24, 300),
  shaft('shaft-b', [520, 110], 0.2, 360),
  shaft('shaft-c', [250, 124], 0.18, 260),
  shaft('shaft-b', [80, 112], 0.16, 330),
  shaft('shaft-a', [760, 96], 0.18, 280),
]);

const SKY_ON_WATER = lights(
  [
    { ...sprite('horizon', [150, 118], 0.5), pulse: 240, parallax: 0.03 },
    { ...sprite('horizon', [300, 120], 0.35), pulse: 300, parallax: 0.03 },
    { ...sprite('reflect-short', [604, 178], 0.45), pulse: 120 },
    { ...sprite('reflect-short', [858, 162], 0.4), pulse: 140 },
  ],
  // behind the layers, so the headland stands over the sun's line and does not let it through
  'back',
);

// no low haze: its cool band lay over the headland's foot as a ruled olive stripe (round 6, row 1)
const SUN_GLITTER = lights(
  [60, 110, 170, 230, 290, 350, 410, 470].map((x, i) => ({
    ...sprite(i % 2 ? 'spark-a' : 'spark-b', [x, 126 + (i % 3) * 5], 0.75),
    pulse: 60 + i * 13,
    parallax: 0.03,
  })),
  'back',
);

// the face of the strand's slope into the sea (the `sand-end` piece at 1200): the sea and its glow
// start along it, so neither laps over the sand
export const SAND_END = [
  [1200, 184],
  [1230, 202],
];

export const BEACH_GLOW = [
  SHAFTS,
  SKY_ON_WATER,
  SUN_GLITTER,
  { kind: 'motes', plane: 'front', count: 14, drift: 0.35, top: 70, bottom: 178 },
  { kind: 'motes', plane: 'back', count: 10, drift: 0.15, top: 90, bottom: 170 },
  { kind: 'birds', plane: 'back', period: 900, y: 58 },
  { kind: 'fireflies', plane: 'front', count: 10, drift: 0.3, top: 110, bottom: 172 },
  // the first glow: the wave's edge on the wet sand, and every step on it lights, laid on as
  // they are, as light added onto the bright sand hardly shows
  ...seaGlow(1200, 1460, 1.5).map((strip) => ({ ...strip, shore: SAND_END })),
  {
    ...glowSteps([[1000, 1460]]),
    blend: 'source-over',
    alpha: 1,
    trail: { sprite: 'step-2', every: 12, keep: 120 },
  },
];
