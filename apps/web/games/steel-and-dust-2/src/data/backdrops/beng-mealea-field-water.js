import { numbered } from './beng-mealea-frames.js';

// drops off the boards and the brink: long after one has fallen the next hangs there
const REST = 14;
const DRIP = numbered('drip-short', 9);
const DRIP_MID = numbered('drip-mid', 10);
const dripping = (x, y, phase, drip = DRIP) => ({
  frames: [...drip, ...Array(REST).fill(drip[0])],
  x,
  y,
  period: 4,
  phase,
});

// the pool under the court, up to the moss and the stones before it
const POOL = {
  ...{ frames: numbered('field-pool', 6), period: 10 },
  ...{ x: 508, foot: 216, blend: 'source-over' },
};

// the water in the sunken court, between its stones and in the vault beside it
const SUNK = {
  ...{ frames: numbered('field-sunk', 6), period: 11 },
  ...{ x: 909, foot: 216, blend: 'source-over' },
};

const WET = {
  kind: 'loops',
  plane: 'road',
  loops: [
    POOL,
    SUNK,
    dripping(224, 141, 0),
    dripping(566, 132, 31),
    dripping(978, 150, 12),
    dripping(998, 150, 57),
    // what the basin spills, through the raiders' boards
    dripping(1130, 135, 9, DRIP_MID),
    dripping(1135, 135, 48, DRIP_MID),
  ],
};

const RINGS = {
  kind: 'puddleRings',
  plane: 'road',
  spots: [
    { x: 224, y: 200 },
    { x: 566, y: 184 },
    { x: 978, y: 203 },
    { x: 998, y: 203 },
    { x: 1132, y: 214 },
    // and in the culvert under the landing
    { x: -118, y: 200 },
    // and on the water in the drain under the court
    { x: 494, y: 207 },
    { x: 526, y: 210 },
  ],
};

const DRAGONFLY = numbered('dress/field-dragonfly', 4);
const dragonfly = (from, to, y, start) => ({
  ...{ frames: DRAGONFLY, period: 3, blend: 'source-over', solid: true },
  ...{ from, to, y, start, speed: 0.7, every: 420 },
});

const FISH = {
  ...{ frames: numbered('field-fish', 2), period: 14, blend: 'source-over', alpha: 0.7 },
  ...{ from: 486, to: 528, y: 210, start: 20, speed: 0.22, every: 420 },
};

const OVER_THE_WATER = {
  kind: 'seaTrails',
  color: 'bird',
  plane: 'road',
  trails: [
    dragonfly(400, 640, 160, 40),
    dragonfly(1050, 880, 172, 0),
    dragonfly(890, 1056, 178, 230),
    FISH,
  ],
};

export const FIELD_WATER = [WET, OVER_THE_WATER, RINGS];
