import { gridOf } from '../missions/specs/21-phnom-da-grid.js';
import { CAVE_LIFE, CAVE_LIFE_FX } from './phnom-da-air-cave-life.js';
import { CAVE_LIGHTS, CAVE_LIGHT_FX } from './phnom-da-air-cave-lights.js';
import { CAVE_STORM, CAVE_STORM_FX } from './phnom-da-air-cave-storm.js';
import { CAVE_WATER, CAVE_WATER_FX } from './phnom-da-air-cave-water.js';

const { at } = gridOf(4);

const four = (name) => [0, 1, 2, 3].map((frame) => `${name}-${frame}`);

const froth = (name, period) => ({ frames: four(name), period, sink: 1 });

// what leaks out of the hollow over the squeeze creeps down the rock (`cave-streak`), lets go of its
// lowest tooth and falls free, a few drops astray beside it; by the great chamber's hole the rain falls
// in: a thin fall off the hole's overhanging lip into the lake, and one thread astray beside it
const FALLS = {
  kind: 'loops',
  plane: 'road',
  loops: [
    { frames: four('cave-streak'), x: 664, y: 67, period: 6 },
    {
      frames: ['cave-thin'],
      x: 664,
      y: 111,
      fall: { to: 176, speed: 2.7, foam: froth('cave-foam', 7) },
    },
    { frames: ['cave-astray'], x: 665, y: 113, phase: 9, fall: { to: 175, speed: 3.1 } },
    // and drops that shine in the shaft he fell by
    { frames: ['cave-astray'], x: 58, y: 34, phase: 5, fall: { to: 128, speed: 3.3 } },
    { frames: ['cave-astray'], x: 76, y: 52, phase: 31, fall: { to: 130, speed: 2.9 } },
    // what sinks into the plank heap comes out again off a tooth of the landing's underside
    {
      frames: ['cave-fall-1'],
      x: 40,
      y: 175,
      alpha: 0.5,
      phase: 11,
      fall: { speed: 2.1 },
    },
    {
      frames: ['cave-fall-1'],
      x: 893,
      y: 40,
      alpha: 0.6,
      phase: 3,
      fall: { speed: 2.1 },
    },
    {
      frames: ['cave-fall-0'],
      x: 884,
      y: 21,
      alpha: 0.8,
      fall: { speed: 2.4, lip: { frames: ['cave-lip'], sink: 3 }, foam: froth('cave-froth', 8) },
    },
  ],
};

// a river snake goes to and fro under the cell, in through one arch and out by the other
const SNAKE = {
  frames: [0, 1, 2, 1].map((frame) => `dress/snake-${frame}`),
  period: 10,
  from: at(26),
  to: at(35),
  speed: 0.24,
  rest: 90,
  paces: true,
  sink: 2,
  wake: 14,
};

const SWIMMERS = ['body', 'wake'].map((part) => ({
  kind: 'swimmers',
  plane: part === 'body' ? 'road' : 'front',
  part,
  swimmers: [SNAKE],
}));

// the shade the rock is multiplied by before any light is added: the roof goes dark toward its top
// and the floors down under them, but for where a flame or the day holds it off
const SHADE = {
  kind: 'loops',
  plane: 'road',
  loops: [{ frames: ['cave-shade'], x: 576, y: 0, blend: 'multiply' }],
};

export const CAVE_AIR = {
  fx: [
    'cave-shade',
    'cave-fall-0',
    'cave-fall-1',
    'cave-lip',
    ...['cave-froth', 'cave-foam', 'cave-streak'].flatMap(four),
    ...['cave-thin', 'cave-astray'],
    ...CAVE_LIGHT_FX,
    ...CAVE_WATER_FX,
    ...CAVE_STORM_FX,
    ...[0, 1, 2].map((frame) => `dress/snake-${frame}`),
    ...CAVE_LIFE_FX,
  ],
  ambient: [
    SHADE,
    ...CAVE_LIGHTS,
    ...CAVE_WATER,
    ...CAVE_STORM,
    FALLS,
    ...SWIMMERS,
    // behind the road, so it lies on the far water at any level and never over the near sheet
    { kind: 'mist', plane: 'back', y: 158, height: 34, drift: 0.7, strength: 0.45 },
    ...CAVE_LIFE,
  ],
};
