import { hopper } from './phnom-banan-air-frog.js';
import { frames, loops, movers } from './phnom-banan-air-kit.js';
import { drips } from './phnom-banan-air-water.js';

// each rimstone basin brims over its lip into the next: [the lip's column, its water's row, how far
// down the next one lies]
const POURS = [
  [304, 116, 16],
  [336, 132, 16],
  [384, 148, 16],
  [416, 164, 16],
];

const pour = ([lip, top, tall], i, flip = false) => ({
  frames: frames(`zs-pour-${tall}`, 8),
  period: 4,
  phase: i * 9,
  x: lip + (flip ? -5 : 5),
  foot: top + tall + 3,
  flip,
});

// and the highest over its back as well, into the step's own small one
const pours = [...POURS.map((one, i) => pour(one, i)), pour([258, 117, 32], 5, true)];

// the light that wanders on the still water under the walk line: [left end, its line's row]
const shimmer = ([x, line], i) => ({
  frames: frames('zs-shimmer', 8),
  period: 11,
  phase: i * 17,
  x: x + 36,
  foot: line + 13,
  alpha: 0.7,
});

const UNDER = [
  [496, 206],
  [628, 206],
  [694, 206],
];
const FRONT = [
  [30, 205],
  [236, 202],
  [330, 202],
  [412, 202],
];

// blind fish in the lower gallery, pale as the stone
const fish = [
  { from: [486, 212], to: [606, 211], start: 0 },
  { from: [770, 213], to: [618, 211], start: 260 },
  { from: [612, 214], to: [776, 212], start: 520 },
].map(({ from, to, start }) => ({
  frames: frames('dress/cv-fish', 2),
  period: 9,
  flip: from[0] > to[0],
  alpha: 0.85,
  path: { kind: 'cross', from, to, ticks: 520, every: 900, start, bob: 1 },
}));

const caves = drips([
  [192, [91, 119], { every: 232, start: 60 }],
  [370, [104, 146], { every: 184, start: 40 }],
  [851, [103, 135], { every: 208, start: 30 }],
  [1020, [58, 168], { every: 296, start: 150 }],
]);

// a pale frog on the wet floor before the drip shrine
const FROG = hopper(
  'cv-frog',
  [
    [576, 184],
    [596, 184],
  ],
  { leaps: [1], start: 210 },
);

export const SHRINE_WATER = [
  loops('back', UNDER.map(shimmer)),
  movers('back', fish),
  loops('road', FRONT.map(shimmer), pours, caves.beads, FROG.sits),
  movers('road', caves.drops, FROG.hops),
];
