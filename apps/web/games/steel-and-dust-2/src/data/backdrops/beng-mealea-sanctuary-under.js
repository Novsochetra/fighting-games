import { numbered } from './beng-mealea-frames.js';
import { litFrames } from './beng-mealea-sanctuary-lamps.js';

// the hole in the shaft's wall under the hoist, and the lamp the raiders left burning on its sill as long as
// the first of the court's does. On the way up the shaft's mouth is laid over the road once more, so what
// moves in it lies over that
const ADIT = { x: 66, foot: 205, middle: 203 };
const GLEAMS = numbered('heap-gleam', 6);
export const IN_THE_ADIT = {
  kind: 'loops',
  plane: 'front',
  loops: [
    { frames: GLEAMS, x: 56, foot: 210, period: 15, phase: 31 },
    { frames: numbered('heap-bank-adit', 8), x: 56, foot: 214, period: 21, phase: 11 },
    // when that goes out this one only burns low, so one warm thing is left under the court
    { frames: ['heap-lit-adit-low'], x: ADIT.x, y: ADIT.middle - 38 },
    { frames: numbered('flame-candle', 6), ...{ x: ADIT.x, foot: ADIT.foot - 1, period: 8 } },
    { frames: litFrames('adit'), x: ADIT.x, y: ADIT.middle - 38, period: 6, lamp: 0 },
    { frames: numbered('flame-lamp', 8), ...{ x: ADIT.x, foot: ADIT.foot, period: 5, lamp: 0 } },
  ].map((loop) => ({ ...loop, blend: 'source-over' })),
};

// the night on the water of the gallery under the court and under the gate, the mist that lies on it behind
// the stones, and the sanctuary's own spring where it falls into it
const onWater = (bay, x, phase) => [
  { frames: numbered(`heap-glint-${bay}`, 6), x, foot: 213, period: 14, phase },
  { frames: numbered(`heap-bank-${bay}`, 8), x, foot: 213, period: 21, phase },
];
export const FLOODED = {
  kind: 'loops',
  plane: 'road',
  loops: [
    ...onWater('court', 191, 0),
    ...onWater('gate', 334, 53),
    { frames: numbered('heap-spring', 6), x: 362, foot: 209, period: 5 },
  ],
};

// water off the roots down the shaft the hoist came up, and off a broken slab under the gate
const DRIPS = [
  { x: 91, y: 176, fall: 46 },
  { x: 301, y: 176, fall: 24 },
];

export const DRIPPING = {
  kind: 'trickle',
  plane: 'road',
  emitters: DRIPS,
  drops: true,
  ride: false,
};
