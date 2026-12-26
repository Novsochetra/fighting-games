// what sends the raft up: the sluice's gate drawn up in three steps, the tongue of water growing out
// from under it, and the flood that runs both ways from where it strikes, lifting the hall's water to
// the well's. The pictures are np_rides_sluice.py's, np_water_rides.py's and np_water_tide.py's
import { playing } from './neak-pean-ride-parts.js';
import { FLOODS, STIRS, WATER_FROM } from './neak-pean-well-head.js';

// what happens at the gate while the raft still waits: the columns and rows it stands at in the
// Conduit, and the ticks of the ride
const atGate = ([left, top], tall, ticks, look) => ({
  x: left,
  from: -top - tall,
  ticks,
  join: true,
  ...look,
});
const GATE = [194, 125];
const GATE_STEPS = [
  [10, 18],
  [18, 26],
  [26, Infinity],
];
const MOUTH = [204, 150];
const GROWS = { from: 18, every: 2, looks: 5 };
const GROWN = GROWS.from + GROWS.every * GROWS.looks;

export const SLUICE = [
  ...GATE_STEPS.map((ticks, i) => atGate(GATE, 43, ticks, { name: `ride/np-sluice-${i + 1}` })),
  ...Array.from({ length: GROWS.looks }, (_, look) => {
    const from = GROWS.from + look * GROWS.every;

    return atGate(MOUTH, 34, [from, from + GROWS.every], { name: `ride/np-gush-in-${look}` });
  }),
  atGate(MOUTH, 34, [GROWN, Infinity], playing('gush', { period: 3 })),
];

// it strikes beside the raft; the hall's water lies 18 rows under the well's, which is full already
export const SURGE = {
  source: 262,
  starts: GROWN - 2,
  pace: 9,
  rise: 16,
  climbs: 18,
  brims: [256, 356],
};
const PASSED = SURGE.starts + SURGE.source / SURGE.pace + SURGE.rise;

// `onWater(up, tall)` places a picture level with the water, so many rows of it over the line
export const floodOf = (onWater) => [
  // the well's own water on the jars alone, from when the raft is boarded till the tide comes
  {
    name: 'ride/np-raft-wet',
    x: 255,
    ticks: [0, PASSED],
    surge: { ...SURGE, part: 'before' },
    ...onWater(2, 20),
  },
  // the water from wall to wall; it stays under the island as that comes down over it
  playing('tide', {
    x: 0,
    ...STIRS,
    ceiling: WATER_FROM,
    ticks: [FLOODS, Infinity],
    surge: { ...SURGE, part: 'sheet' },
    ...onWater(6, 80),
  }),
  playing('surge', {
    period: 4,
    ticks: [FLOODS, PASSED],
    surge: { ...SURGE, part: 'front', line: 9 },
    ...onWater(9, 24),
  }),
];

// the island's noon on that water, once the raft is far enough up for it to reach down there
export const noonOn = (onWater) =>
  [
    [148, -4],
    [262, -9],
  ].map(([x, up]) => ({
    name: 'ride/np-well-noon-0',
    frames: [0, 1].map((frame) => `ride/np-well-noon-${frame}`),
    period: 24,
    x,
    ...onWater(up, 14),
    fade: [0.56, 0.7, 0.9, 0.95],
  }));
