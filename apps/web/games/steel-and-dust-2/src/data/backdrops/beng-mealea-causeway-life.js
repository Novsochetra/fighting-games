import { FRONT_LOOPS, IN_THE_HALL, ROAD_LOOPS, SUN_ROAD } from './beng-mealea-causeway-moving.js';
import { numbered, ordered } from './beng-mealea-frames.js';
import { LIFE_IN_THE_AIR } from './beng-mealea-life.js';

const of = (animal) => LIFE_IN_THE_AIR[animal];

// the near water lies before the feet of the columns, from the start of the road to the crossing's lake
const NEAR_WATER = { frames: numbered('moat-near', 4), period: 11, x: 428, y: 195 };

const DUGOUT = { frames: numbered('moat-dugout', 4), period: 28, x: 1020, foot: 219 };

const bed = (name, x, foot, phase = 0) => ({
  frames: numbered(`moat-bed-${name}`, 4),
  period: 26,
  x,
  foot,
  phase,
});

// nothing tall before the vaults, where the fight goes on just over the water, and nothing at all over the slabs
// that lie under it there
const ON_THE_WATER = [
  bed('pads', -112, 215),
  bed('stems', 88, 213, 50),
  bed('pads', -22, 211, 9),
  bed('low', 214, 212, 14),
  bed('great', 312, 214, 71),
  bed('pads', 398, 209, 40),
  bed('low', 622, 213, 22),
  bed('pads', 706, 210, 31),
  bed('stems', 668, 213, 5),
  bed('pads', 762, 211, 60),
  bed('low', 858, 213, 47),
  bed('pads', 924, 211, 12),
];

const swimming = (animal, x, foot, phase = 0) => ({
  frames: of(animal).frames,
  period: of(animal).period,
  x,
  foot,
  phase,
});

// a buffalo cools herself by the terrace's pier: her back rises and falls, an ear flicks, and now and then she
// sinks to her horns and comes up
const BUFFALO = {
  frames: ordered('moat-buffalo', '0011001123001100112301100445666665540011'),
  period: 22,
  x: 452,
  foot: 222,
};

const IN_THE_WATER = [
  BUFFALO,
  swimming('fish-ring', 74, 213),
  swimming('fish-ring', 158, 208, 90),
  swimming('fish-ring', 380, 213, 40),
  swimming('fish-ring', 742, 209, 120),
  swimming('frog', -14, 212),
  swimming('frog', 930, 210, 33),
];

// the camp's fire and the lamp in the first vault, broken up by the ripple under them
const warmWater = (x, phase) => ({
  frames: numbered('moat-warm-water', 4),
  period: 8,
  x,
  foot: 210,
  phase,
});

export const WATER_LOOPS = [
  NEAR_WATER,
  warmWater(793, 0),
  warmWater(500, 13),
  DUGOUT,
  ...ON_THE_WATER,
  ...IN_THE_WATER,
];

const dragonfly = (from, to, row, start) => ({
  frames: of('dragonfly').frames,
  period: 3,
  from,
  to,
  speed: 0.7,
  rest: 46,
  paces: true,
  row,
  bob: 3,
  bobPeriod: 44,
  start,
});

export const DRAGONFLIES = [
  dragonfly(-60, 30, 178, 0),
  dragonfly(150, 226, 190, 60),
  dragonfly(560, 660, 186, 20),
  dragonfly(700, 776, 182, 90),
];

export const FLYERS = [
  {
    frames: of('egret-fly').frames,
    period: 7,
    blend: 'source-over',
    parallax: 0.3,
    solid: true,
    from: -160,
    to: 640,
    y: 128,
    speed: 0.75,
    every: 1500,
    start: 260,
  },
  {
    frames: of('swifts').frames,
    period: 7,
    blend: 'source-over',
    parallax: 0.12,
    solid: true,
    from: 480,
    to: -120,
    y: 58,
    speed: 0.5,
    every: 1700,
    start: 0,
  },
];

export const SMOKE = { frames: numbered('moat-smoke', 8), period: 9, x: 815, foot: 146 };

const framesOf = (list) => list.flatMap(({ frames }) => frames);

export const CAUSEWAY_FX = [
  ...framesOf([...WATER_LOOPS, ...ROAD_LOOPS, ...IN_THE_HALL, ...FRONT_LOOPS, SUN_ROAD, SMOKE]),
  ...framesOf(DRAGONFLIES),
  ...framesOf(FLYERS),
];
