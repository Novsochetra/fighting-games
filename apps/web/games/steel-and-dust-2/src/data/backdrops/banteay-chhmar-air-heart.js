import { dragonfly, frog, moth } from './banteay-chhmar-air-life.js';
import {
  fireflies,
  flight,
  fluttering,
  loops,
  perched,
  play,
  seq,
} from './banteay-chhmar-air-make.js';

const NIGHTBIRDS = flight('back', 0.5, [
  {
    frames: seq('bc-nightbird', 4),
    from: [820, 74],
    to: [-20, 104],
    speed: 0.9,
    every: 1500,
    bob: 5,
  },
]);

const CROWN = fireflies([{ x: 334, y: 44, rx: 190, ry: 52, count: 40, sync: 24 }], {
  plane: 'back',
  parallax: 0.35,
});

const LIGHTS = fireflies([
  { x: 70, y: 138, rx: 110, ry: 30, count: 6 },
  { x: 376, y: 142, rx: 130, ry: 34, count: 16, sync: 6 },
  { x: 610, y: 108, rx: 200, ry: 44, count: 9 },
  { x: 900, y: 124, rx: 160, ry: 40, count: 8 },
  { x: 1074, y: 148, rx: 140, ry: 30, count: 16, sync: 8 },
]);

const MOTHS = fluttering(
  [
    [330, 154],
    [724, 155],
    [842, 155],
    [1040, 155],
  ].flatMap(([x, y], i) => [moth(x + 2, y, { phase: i * 29, reach: [8, 6] })]),
  { plane: 'back', parallax: 0.65 },
);

// the eclipse is their night
const SLEEPERS = loops('road', [play('bc-rail', 4, { x: 129, foot: 129, period: 34 })]);

const DRIPS = loops('front', [
  play('bc-drip', 12, { x: 196, foot: 184, period: 7 }),
  play('bc-drip', 12, { x: 244, foot: 184, period: 9, phase: 60 }),
  play('bc-drip', 12, { x: 548, foot: 168, period: 8, phase: 25 }),
]);

const FROGS = perched([frog(446, 152, 3), frog(992, 144, 31)]);

const WINGS = fluttering([dragonfly('blue', [360, 150], { leg: 130, hover: 0.75 })]);

export const HEART_AIR = {
  ambient: [
    { kind: 'hideTell', plane: 'front' },
    NIGHTBIRDS,
    CROWN,
    MOTHS,
    SLEEPERS,
    FROGS,
    DRIPS,
    WINGS,
    LIGHTS,
  ],
};
