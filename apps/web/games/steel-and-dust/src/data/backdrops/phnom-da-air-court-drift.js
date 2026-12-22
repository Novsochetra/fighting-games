const playing = (name) => [0, 1, 2, 3].map((frame) => `${name}-${frame}`);

// the crate and the basket are lifted off with the flood, and gone again before it is down
const LIFTED = [182, 168];

// what is left of the raiders' camp, adrift the way the flood goes, from the left to the right and
// round again: its planks at the arches' foot while the water is low, all of it over the paving and
// round the fighters' ankles once he has called it up; [picture, where it is at first, speed, sink]
const DRIFTING = [
  ['dress/court-crate-adrift', 220, 0.09, 3, LIFTED],
  ['dress/court-plank-long', 110, 0.11, 1],
  ['dress/court-plank-short', 250, 0.14, 1],
  ['dress/court-basket-adrift', 60, 0.1, 3, LIFTED],
];
const [FROM, TO] = [-24, 408];

const adrift = ([picture, at, speed, sink, shows], i) => ({
  frames: [picture],
  from: FROM,
  to: TO,
  speed,
  start: Math.round((FROM - at) / speed),
  sink,
  bob: 1,
  bobPeriod: 120 + i * 30,
  wake: 20,
  shows,
});

const DRIFT = DRIFTING.map(adrift);

// the flood goes on through the causeway while it is low: a wave stands off each pier, and every few
// seconds what the frangipani dropped comes out from under an arch
const LOW = [178, 189];

const PIER_WAVES = [67, 87, 192, 259, 384].map((x, i) => ({
  frames: playing('dress/court-pier-wave'),
  x: x + 11,
  y: 0,
  onWater: true,
  shows: LOW,
  period: 7 + (i % 3),
  phase: i * 9,
}));

const DROPPED = [
  ['petal', 162, 224, 0.16, 760, 0],
  ['leaf', 228, 284, 0.13, 980, 260],
  ['petal', 236, 262, 0.1, 1130, 640],
  ['petal', 72, 128, 0.14, 890, 430],
].map(([name, from, to, speed, every, start]) => ({
  frames: [`dress/court-${name}-adrift`],
  from,
  to,
  speed,
  every,
  start,
  sink: 0,
  bob: 1,
  shows: LOW,
}));

export const CURRENT = [
  { kind: 'loops', plane: 'front', loops: PIER_WAVES },
  { kind: 'swimmers', plane: 'front', swimmers: DROPPED },
];

export const DRIFT_BODIES = { kind: 'swimmers', plane: 'road', part: 'body', swimmers: DRIFT };
export const DRIFT_WAKES = { kind: 'swimmers', plane: 'front', part: 'wake', swimmers: DRIFT };
export const DRIFT_FX = [
  ...DRIFTING.map(([picture]) => picture),
  ...playing('dress/court-pier-wave'),
  'dress/court-petal-adrift',
  'dress/court-leaf-adrift',
];
