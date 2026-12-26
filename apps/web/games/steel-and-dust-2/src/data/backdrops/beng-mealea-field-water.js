import { numbered } from './beng-mealea-frames.js';

// drops off the boards and the balcony: long after one has fallen the next hangs there
const REST = 14;
const DRIP = numbered('drip-short', 9);
const dripping = (x, y, phase) => ({
  frames: [...DRIP, ...Array(REST).fill(DRIP[0])],
  x,
  y,
  period: 4,
  phase,
});

// the rain that stands at the temple's foot, from the court on and as far under the roofs as one sees from here
const FOOT = {
  ...{ frames: numbered('field-water', 3), period: 15 },
  ...{ x: 906, foot: 216, blend: 'source-over' },
};

const WET = {
  kind: 'loops',
  plane: 'road',
  loops: [FOOT, dripping(566, 132, 31), dripping(894, 176, 12), dripping(910, 176, 57)],
};

const RINGS = {
  kind: 'puddleRings',
  plane: 'road',
  spots: [
    { x: 514, y: 209 },
    { x: 894, y: 208 },
    { x: 910, y: 210 },
    { x: 1132, y: 210 },
  ],
};

const DRAGONFLY = numbered('dress/dragonfly', 2);
const dragonfly = (from, to, y, start) => ({
  ...{ frames: DRAGONFLY, period: 3, blend: 'source-over', solid: true },
  ...{ from, to, y, start, speed: 0.7, every: 420 },
});

const OVER_THE_WATER = {
  kind: 'seaTrails',
  color: 'bird',
  plane: 'road',
  trails: [dragonfly(1050, 880, 172, 0), dragonfly(890, 1056, 178, 230)],
};

export const FIELD_WATER = [WET, OVER_THE_WATER, RINGS];
