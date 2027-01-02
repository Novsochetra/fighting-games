import { perchesOn } from './phnom-kulen-scene-make.js';

const LEFT = -296;
const fx = (name) => `pk2-river-${name}`;

const FALL = [fx('fall-1'), fx('fall-2')];
const SPLASH = [fx('splash-1'), fx('splash-2')];
const [LILIES, LILIES_TURNED] = [fx('lilies'), fx('lilies-turned')];
const [HERON, FISHES] = [fx('heron'), fx('heron-fishes')];
const [KINGFISHER, FLIES] = [fx('kingfisher'), fx('kingfisher-flies')];
const [OTTER, SWIMS] = [fx('otter'), fx('otter-swims')];
const TURTLE = fx('turtle');
const DRAGONFLIES = [fx('dragonfly'), fx('dragonfly-blue')];

export const FALL_BEHIND = [
  { kind: 'loops', loops: perchesOn(LEFT, [{ x: 928, foot: 187, frames: FALL, period: 7 }]) },
];

const ANIMALS = [
  { x: 207, foot: 202, frames: [HERON, HERON, HERON, FISHES, FISHES, HERON], period: 90 },
  { x: 624, foot: 152, frames: [TURTLE] },
  {
    x: 982,
    foot: 128,
    frames: [KINGFISHER],
    flees: { near: 70, frames: [FLIES], period: 8, vx: 2.2, vy: 0.8, ticks: 170 },
  },
  { x: 1087, foot: 89, frames: [OTTER] },
];

// another otter goes to and fro across the pool under the bridge
const SWIMMER = [
  {
    x: 520,
    foot: 171,
    frames: [SWIMS],
    period: 20,
    stalks: { from: 516, to: 690, speed: 0.34, rest: 90, frames: [SWIMS], period: 20 },
  },
];

// what lies on the water, over the feet of whoever stands in it, and the foam under the fall
const ON_THE_WATER = [
  { x: 275, foot: 194, frames: [LILIES] },
  { x: 529, foot: 180, frames: [LILIES_TURNED] },
  { x: 944, foot: 190, frames: SPLASH, period: 7 },
];

export const RIVER_AIR = [
  { kind: 'bcPerch', plane: 'road', perches: perchesOn(LEFT, ANIMALS) },
  { kind: 'bcPerch', plane: 'along', perches: perchesOn(LEFT, SWIMMER) },
  { kind: 'loops', plane: 'front', loops: perchesOn(LEFT, ON_THE_WATER) },
  {
    kind: 'butterflies',
    plane: 'front',
    count: 3,
    drift: 1,
    top: 112,
    bottom: 166,
    frames: DRAGONFLIES.map((name) => [name]),
  },
  { kind: 'leaves', plane: 'back', count: 3, drift: 1, wind: 0.14, shapes: 'leaves' },
  { kind: 'motes', plane: 'front', count: 10, drift: 0.95, top: 60, bottom: 176 },
];

export const RIVER_FX = [
  ...[...FALL, ...SPLASH, LILIES, LILIES_TURNED, HERON, FISHES, KINGFISHER, FLIES],
  ...[OTTER, SWIMS, TURTLE, ...DRAGONFLIES],
];
