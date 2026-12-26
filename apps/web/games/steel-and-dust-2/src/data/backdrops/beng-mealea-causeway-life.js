import { ROAD_LOOPS } from './beng-mealea-causeway-moving.js';
import { numbered } from './beng-mealea-frames.js';
import { LIFE_IN_THE_AIR } from './beng-mealea-life.js';

const of = (animal) => LIFE_IN_THE_AIR[animal];

// the near water lies before the feet of the columns, from the start of the road to the crossing's lake
const NEAR_WATER = { frames: numbered('moat-near', 4), period: 11, x: 428, y: 195 };

const lying = (name, x, foot) => ({ frames: [`moat-new-${name}`], period: 60, x, foot });

// nothing over the slabs in the vaults, where the fight goes on just over the water
const ON_THE_WATER = [
  lying('pads', -214, 212),
  lying('pads', -38, 210),
  lying('pads', 78, 211),
  lying('lotus', 236, 213),
  lying('pads', 372, 210),
  lying('pads', 442, 213),
  lying('lotus', 640, 213),
  lying('pads', 722, 210),
  lying('lotus', 860, 213),
  lying('pads', 1004, 211),
];

const swimming = (animal, x, foot, phase = 0) => ({
  frames: of(animal).frames,
  period: of(animal).period,
  x,
  foot,
  phase,
});

const IN_THE_WATER = [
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
  warmWater(496, 13),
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
    frames: of('doves').frames,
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

const framesOf = (list) => list.flatMap(({ frames }) => frames);

export const CAUSEWAY_FX = [
  ...framesOf([...WATER_LOOPS, ...ROAD_LOOPS]),
  ...framesOf(DRAGONFLIES),
  ...framesOf(FLYERS),
];
