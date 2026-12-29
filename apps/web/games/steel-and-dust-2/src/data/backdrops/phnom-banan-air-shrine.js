import { air, HIDE_TELL, lights, loops, movers, wingBeat } from './phnom-banan-air-kit.js';
import { glowing, motes, shaft } from './phnom-banan-air-light.js';
import { SHRINE_WATER } from './phnom-banan-air-shrine-water.js';
import { bat, burst } from './phnom-banan-air-small.js';

const roost = burst(171, 41, {
  every: 960,
  start: 500,
  ways: [
    [-200, 30],
    [-150, -8],
    [130, 4],
    [190, 46],
    [70, -16],
  ],
});

// swallows that loop under the planks of the cliff path, each on a round of its own
const swallows = [
  { from: [-384, 132], to: [8, 176], every: 330, start: 0, ticks: 190 },
  { from: [6, 146], to: [-390, 190], every: 370, start: 150, ticks: 210 },
  { from: [-380, 188], to: [-20, 126], every: 430, start: 260, ticks: 200 },
  { from: [-10, 92], to: [-390, 62], every: 520, start: 90, ticks: 240 },
  { from: [-390, 112], to: [0, 150], every: 470, start: 350, ticks: 230 },
  { from: [-24, 196], to: [-384, 138], every: 400, start: 40, ticks: 180 },
].map(({ from, to, every, start, ticks }) => ({
  frames: wingBeat('air-swallow'),
  period: 4,
  path: { kind: 'cross', from, to, ticks, every, start, bob: 14 },
}));

// the tokay on the cliff over the planks: still, then a wriggle
const WRIGGLE = [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1];
const tokay = {
  frames: WRIGGLE.map((pose) => `dress/zs-tokay-${pose}`),
  period: 14,
  x: -47,
  foot: 86,
};

// the evening's gold under the brow, as far as the terraces: a light would add up to white here
const sun = { frames: ['zs-wedge'], period: 60, x: 108, foot: 198 };

export const SHRINE_AIR = air([
  lights(
    'back',
    shaft('mint', 330, 10, { alpha: 0.8, pulse: 620 }),
    shaft('mint-thin', 384, 14, { alpha: 0.7, pulse: 470 }),
    shaft('mint-thin', 640, 6, { alpha: 0.6, pulse: 540 }),
    glowing('halo-honey', 632, 82, { flicker: 0.16 }),
    glowing('halo-honey', 756, 82, { flicker: 0.16 }),
    glowing('halo-big', 1065, 76, { flicker: 0.12 }),
  ),
  loops('back', sun, roost.cluster, tokay),
  ...SHRINE_WATER,
  movers(
    'back',
    roost.movers,
    motes('', 30, [60, 150], { count: 10, wide: 74 }),
    motes('-mint', 396, [50, 140], { count: 9, wide: 60 }),
    motes('-mint', 662, [56, 140], { count: 6, wide: 40 }),
  ),
  movers(
    'road',
    swallows,
    bat([330, 66], [40, 108], { every: 740, start: 120 }),
    bat([880, 58], [1180, 96], { every: 1130, start: 640, ticks: 150 }),
  ),
  HIDE_TELL,
]);
