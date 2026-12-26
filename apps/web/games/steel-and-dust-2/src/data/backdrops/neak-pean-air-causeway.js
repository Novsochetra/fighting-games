import { CAUSEWAY_LAKE } from './neak-pean-air-causeway-lake.js';
import { fallOf } from './neak-pean-air-falls.js';
import { air, frames, loops, movers, HIDE_TELL } from './neak-pean-air-kit.js';
import { fish, flock, litter, swallow } from './neak-pean-air-life.js';
import { leaper } from './neak-pean-air-water.js';

// the causeway's own fish, olive under its clear water
const swimmer = (name, way, y, { count = 4, ...options }) => ({
  ...fish(name, way, y, options),
  frames: frames(`dress/${name}`, count),
});

// the False Naga far down under the great arch: it comes up out of the deep, goes by, and is lost in it
// again (np_false_naga_lake.py)
const STROKES = 44;
const depthAt = (stroke) =>
  ['-far2', '-far2', '-far1', '-far1'][Math.min(stroke, STROKES - 1 - stroke)] ?? '';

const LOOMS = {
  ...fish('np-deep', [0, 0], 0),
  frames: Array.from({ length: STROKES }, (_, i) => `dress/np-deep${depthAt(i)}-${i % 4}`),
  path: {
    kind: 'leap',
    from: [560, 200],
    to: [668, 194],
    height: 0,
    ticks: 420,
    every: 1080,
    start: 300,
  },
};

const ripple = (x, phase, row = 172) => ({
  frames: [...frames('dress/cw-ripple', 6), 'air-off', 'air-off', 'air-off'],
  period: 9,
  phase,
  x,
  y: row - 4,
});

const LAKE = 197;

// over the worn sills of the weir's two mouths and out of its side spout, down to the lake
const WEIR_FALLS = [
  fallOf('dress/cw-fall-left', { x: 97, y: 171, wide: 20, to: LAKE }),
  fallOf('dress/cw-fall-right', { x: 125, y: 171, wide: 20, to: LAKE, speed: 2.3, phase: 31 }),
  fallOf('dress/cw-fall-spout', { x: 150, y: 168, wide: 4, to: LAKE, phase: 7, crest: false }),
];

// a leaf at a time off the fig on the gate: it comes down on the lake behind the walk and lies on it a while
const GATE_LEAF = litter([674, 682], [42, 171], {
  kind: 'turn-fig',
  count: 1,
  start: 90,
  floats: 12,
});

// the stork on the nest of the landing's dead tree looks about, preens, and sees to its nest
const STORK = {
  frames: [0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 2, 2, 0, 2, 2].map(
    (pose) => `dress/cw-stork-${pose}`,
  ),
  period: 48,
  x: 110,
  y: 87,
  parallax: 0.6,
};

export const CAUSEWAY_AIR = air(
  [
    loops('back', STORK),
    movers('back', flock([440, 58], [-100, 70], { count: 3, start: 800 })),
    movers('road', GATE_LEAF),
    movers(
      'road',
      swimmer('cw-carp', [330, 376], 190, { ticks: 420, start: 130 }),
      LOOMS,
      swimmer('cw-carp', [968, 1030], 206, { ticks: 440, start: 120 }),
    ),
    loops(
      'road',
      WEIR_FALLS,
      ripple(106, 20, 201),
      ripple(135, 52, 202),
      // and round the feet of the stepping pillars, the boardwalk's posts and the raft
      ripple(424, 40),
      ripple(836, 66),
      // and before the boat house, where its boat rocks
      ripple(958, 75),
      ripple(1004, 30),
      ripple(1084, 0),
    ),
    // the corner of the weir and its fallen stones stand before both waters, the high and the low
    loops('front', { frames: ['dress/cw-weir-pier'], period: 60, x: 133, y: 150 }),
    // as does the pier at the Pools' way in, or the high one would end across its face
    loops('front', { frames: ['dress/cw-pools-pier'], period: 60, x: 1298, y: 170 }),
    movers('over', swallow([40, 60], [640, 76]), leaper(348, 172, { every: 540, start: 60 })),
    HIDE_TELL,
  ],
  // laid behind the layers by neak-pean-life-lake.js; named here so that its pictures are loaded
  { far: CAUSEWAY_LAKE },
);
