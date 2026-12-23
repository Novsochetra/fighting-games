import { lastOf } from '../../lib/lists.js';
import { numbered } from './beng-mealea-frames.js';

const ROAD = 184;
// the rain water of the sunken floor (24-beng-mealea-passages.js, `shallows`)
const WATER = { from: 244, to: 356, line: ROAD + 4 };
const MIDDLE = (WATER.from + WATER.to) / 2;
const ON_IT = { x: MIDDLE, y: WATER.line + 1 };
const DRUM = 292;
// the lamp that stands by it, in the order of the road
const BY_THE_FLOOD = 2;
const LOW_WATER = ROAD + 21;
const HOLE_WATER = ROAD + 9;

const loops = (plane, list) => ({
  kind: 'loops',
  plane,
  loops: list.map((loop) => ({ blend: 'lighter', ...loop })),
});

// a drop off the vault, which bursts 113 rows under `y`, then a while without one
const DROP = numbered('drip-long', 11);
const RING = numbered('ring-flood', 6);
const dripping = (x, y, phase) => ({
  frames: [...DROP, ...Array(9).fill(lastOf(DROP))],
  x,
  y,
  period: 6,
  phase,
  blend: 'source-over',
});

// water that finds its way down a wall, and never the same way twice
const running = (x, y, phase, alpha = 0.7) => ({
  frames: numbered('trickle-cool', 4),
  x,
  y,
  period: 7,
  phase,
  alpha,
});

// the rain that comes all the way down the hoist's shaft, into what is left of the flood where the stair
// has gone through (24-beng-mealea-passages.js, `shallows`)
const FALLS = 990;
const DRAIN_WATER = ROAD + 12;
const RAIN = [
  { frames: numbered('pass-fall', 12), x: FALLS, y: 0, period: 3, blend: 'source-over' },
  {
    frames: numbered('splash-flood', 6),
    x: FALLS,
    foot: DRAIN_WATER + 2,
    period: 4,
    blend: 'source-over',
  },
  { frames: RING, x: FALLS - 4, y: DRAIN_WATER - 2, period: 7, blend: 'source-over' },
];

// what hangs in the shaft moves in the air it draws
const IN_THE_SHAFT = [
  {
    frames: [0, 1, 2, 3].map((turn) => `pass-hang-${turn}`),
    x: 1030,
    y: 0,
    period: 34,
    blend: 'source-over',
  },
];

export const PASSAGES_WATER = [
  loops('road', [
    ...RAIN,
    ...IN_THE_SHAFT,
    // the top of what the jar stands on, out of the water
    { frames: ['pass-drum-top'], x: DRUM, y: ROAD, blend: 'source-over' },
    // what the flood, and the still water of the old gallery under both the broken floors, throw on the
    // wall (bm_scene_pass_waver.py)
    { frames: numbered('pass-waver-flood', 8), x: MIDDLE - 4, y: ROAD - 40, period: 15 },
    { frames: numbered('pass-waver-hall', 8), x: 486, y: 158, period: 17 },
    { frames: numbered('pass-waver-store', 8), x: 790, y: 158, period: 19 },
    // the water that runs on under the gallery
    { frames: numbered('pass-under', 4), x: 172, y: WATER.line + 1, period: 13, alpha: 0.8 },
    // and in the bay under the camp and the drain under the hoist's hall
    { frames: numbered('pass-drain', 4), x: 964, y: WATER.line + 1, period: 11, alpha: 0.8 },
    // and what the cellars' broken paving lets one see of it: the lamps on their floors, and the day
    { frames: numbered('pass-low-hall', 4), x: 484, y: LOW_WATER, period: 10 },
    { frames: numbered('pass-low-store', 4), x: 780, y: LOW_WATER, period: 12 },
    running(318, 118, 0),
    running(98, 112, 11, 0.9),
    running(48, 160, 23),
    running(702, 100, 5),
    running(1046, 70, 17, 0.9),
    running(1046, 122, 3, 0.8),
    running(918, 158, 13, 0.8),
  ]),
  loops('front', [
    // the ring round what the jar stands on, both of them in the water, and over that the light on it: the day's, and
    // the lamp's own, or hers while she keeps that low
    {
      frames: numbered('pass-drum-under', 4),
      x: DRUM,
      y: WATER.line,
      period: 13,
      blend: 'source-over',
    },
    { frames: numbered('pass-gleam', 4), ...ON_IT, period: 9 },
    { frames: numbered('pass-gleam-warm', 4), ...ON_IT, period: 9, lamp: BY_THE_FLOOD },
    {
      frames: numbered('pass-gleam-cold', 4),
      ...ON_IT,
      period: 11,
      lamp: BY_THE_FLOOD,
      cold: true,
    },
    { frames: numbered('glints-flood', 6), x: MIDDLE, y: WATER.line - 2, period: 12, alpha: 0.5 },
    { frames: RING, x: 312, y: WATER.line - 1, period: 20, blend: 'source-over' },
    dripping(312, 74, 0),
    // through the hole in the hall's floor, into its cellar
    dripping(508, 94, 70),
    { frames: RING, x: 508, y: ROAD + 7, period: 20, phase: 70, blend: 'source-over' },
    // off the roof the raiders have propped, into the hole its weight has made
    dripping(656, 136, 44),
    { frames: RING, x: 656, y: HOLE_WATER - 1, period: 20, phase: 44, blend: 'source-over' },
    dripping(588, 72, 30),
    dripping(822, 79, 52),
    dripping(940, 47, 104),
  ]),
];
