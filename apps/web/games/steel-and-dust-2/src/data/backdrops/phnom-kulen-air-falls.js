import { perchesOn } from './phnom-kulen-scene-make.js';

const LEFT = -296;
const fx = (name) => `pk2-falls-${name}`;

const [EAGLE, SWALLOW, SQUIRREL] = ['eagle', 'swallow', 'squirrel'].map(fx);
const BEATS = [fx('swallow-up'), fx('swallow-down')];

// what the Great Fall throws up at its foot, and the finer spray that drifts on over the valley
export const SPRAY = [
  { kind: 'mist', y: 128, height: 56, drift: 0.03, strength: 1.7, color: 'spray' },
  { kind: 'mist', y: 96, height: 88, drift: 0.05, strength: 0.6, color: 'spray' },
];

const ANIMALS = [
  // on a twig of the bush under the cave's roof
  { x: 82, foot: 66, faces: 'left', frames: [SWALLOW] },
  { x: 770, foot: 90, frames: [SQUIRREL] },
];

// it hangs on the wind over the valley, from one wall to the other and back
const soars = (from, to, start) => ({
  ...{ from, to, start, speed: 0.34, every: 3200, bob: 3 },
  ...{ frames: [EAGLE], period: 60 },
});

// they fly over the valley, behind all that stands by the road
export const OVER_THE_VALLEY = [
  {
    kind: 'bcFlight',
    parallax: 0.24,
    birds: [soars([-120, 66], [660, 42], 560), soars([660, 50], [-120, 74], 2160)],
  },
  {
    ...{ kind: 'swallows', frames: BEATS },
    ...{ count: 4, row: 150, low: 10, high: 104, speed: 1.5, every: 620 },
  },
];

export const FALLS_AIR = [
  { kind: 'bcPerch', plane: 'road', perches: perchesOn(LEFT, ANIMALS) },
  {
    ...{ kind: 'motes', plane: 'front', color: 'spray' },
    ...{ count: 16, drift: 0.9, top: 40, bottom: 180 },
  },
];

export const FALLS_FX = [EAGLE, SWALLOW, ...BEATS, SQUIRREL];
