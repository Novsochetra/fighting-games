import { four } from './phnom-da-air-cut-water.js';

const adrift = (name) => four(`dress/cut-adrift-${name}`);
// no two things afloat together rise and dip in step
const bobOf = (place) => 12 + (place % 8);
const mirrored = (name) => four(`dress/cut-mirror-${name}`);

const mirrorAt = (name, x, look) => ({
  frames: mirrored(name),
  x,
  y: 1,
  period: 7,
  phase: x,
  onWater: true,
  ...look,
});

// the rust of the piers under their feet: at the last level the water stands over the low ones, and
// others are at its edge
const PIERS = [
  { ...mirrorAt('piers', 576), period: 13, shows: [159, 166] },
  { ...mirrorAt('camp', 576), period: 13, shows: [166, 159] },
];

export const CUT_MIRRORS = [
  ...PIERS,
  mirrorAt('thin', 57, { alpha: 0.7 }),
  mirrorAt('thin', 200, { alpha: 0.8 }),
  mirrorAt('wide', 320, { alpha: 0.85 }),
  mirrorAt('mid', 372, { alpha: 0.8 }),
  mirrorAt('thin', 617, { alpha: 0.7 }),
  mirrorAt('mid', 746, { alpha: 0.8 }),
  mirrorAt('thin', 962, { alpha: 0.7 }),
];

// what the quarry lost to the water before its benches, no two alike, till the last flood takes them:
// blocks the crane let go of, a cart's wheel, a carrying basket
const SUNKEN = [
  ['blocks-a', 232, 4],
  ['wheel', 556, 3],
  ['basket', 806, 0],
].map(([name, x, y]) => ({
  frames: adrift(name),
  x,
  y,
  period: bobOf(x),
  phase: x,
  onWater: true,
  shows: [159, 167],
}));

// and what the last flood lifts off the camp's floor and turns about before the yard
const SWEPT = [
  ['plank', 902, 19],
  ['weed', 1018, 13],
  ['runner', 826, 27],
].map(([name, x, y]) => ({
  frames: adrift(name),
  x,
  y,
  period: bobOf(x),
  phase: x,
  onWater: true,
  shows: [167, 159],
}));

// two boards of the yard's cover, worked loose by the last flood, bob before it on their ties
const LOOSE = [
  ['loose-a', 1066, 0],
  ['loose-b', 1104, 1],
].map(([name, x, y]) => ({
  frames: adrift(name),
  x,
  y,
  period: bobOf(x),
  phase: x,
  onWater: true,
  shows: [167, 159],
}));

export const CUT_AFLOAT = [...SUNKEN, ...SWEPT, ...LOOSE];

// what the flood carries off out of the quarry, one lane nearer the eye than the road: the lower on
// the screen, the quicker it goes by; low enough to pass before the foot of what lies sunk
const LANE = { from: 1300, to: -240, speed: 0.15 };
const EVERY = Math.ceil((LANE.from - LANE.to) / LANE.speed);
const LOAD = [
  ['plank', 206],
  ['straw', 211],
  ['runner', 205],
  ['weed', 209],
  ['plank', 214],
  ['weed', 213],
  ['runner', 211],
];

export const CUT_ADRIFT = LOAD.map(([name, row], i) => ({
  ...LANE,
  frames: adrift(name),
  period: bobOf(i * 5),
  every: EVERY,
  start: -Math.round((EVERY * (i + 0.35 * (i % 2))) / LOAD.length),
  fade: 0,
  parallax: 1 + (row - 190) * 0.006,
  row,
}));

export const CUT_ADRIFT_FX = [
  ...['plank', 'runner', 'straw', 'weed', 'blocks-a', 'wheel', 'basket'].flatMap(adrift),
  ...['loose-a', 'loose-b'].flatMap(adrift),
  ...['wide', 'mid', 'thin', 'piers', 'camp'].flatMap(mirrored),
];
