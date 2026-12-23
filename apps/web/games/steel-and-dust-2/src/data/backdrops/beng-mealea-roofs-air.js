import { numbered, ordered } from './beng-mealea-frames.js';
import { lights } from './beng-mealea-light.js';
import { LAST_GALLERY } from './beng-mealea-roofs-last.js';
import { ROOFS_LOOPS } from './beng-mealea-roofs-loops.js';

// swifts over the trees: loose flocks far off, and now and then one that cuts across close by
const flying = (sprite, count, parallax, period) => (y, from, to, timing) => ({
  frames: numbered(sprite, count),
  period,
  blend: 'source-over',
  solid: true,
  parallax,
  from,
  to,
  y,
  ...timing,
});
const flock = flying('dress/swifts', 8, 0.1, 8);
const lone = flying('dress/swift', 4, 0.3, 5);

// the two giants beside the roofs, over their own trunks in the crowns' layer
const crown = (name, x, y, period) => ({
  frames: ordered(`dress/roofs-crown-${name}`, '001223'),
  x,
  y,
  period,
  parallax: 0.5,
});

const LAMP = { x: 979, flame: 81 };

export const ROOFS_AIR = [
  {
    kind: 'seaTrails',
    color: 'bird',
    plane: 'back',
    trails: [
      flock(50, -60, 470, { speed: 0.6, every: 930, start: -290 }),
      flock(72, 480, -60, { speed: 0.45, every: 1240, start: -480 }),
      flock(42, -60, 470, { speed: 0.8, every: 1130, start: -60 }),
      lone(84, 640, -40, { speed: 1.9, every: 610, start: -150 }),
      lone(62, -40, 640, { speed: 2.2, every: 790, start: -90 }),
    ],
  },
  {
    kind: 'loops',
    plane: 'back',
    loops: [crown('near', 0, 75, 13), crown('lean', 304, 77, 17)],
  },
  lights('back', [
    { name: 'shaft-roof', x: 330, y: 22, alpha: 0.34, pulse: 620, parallax: 0.5 },
    // not over the porch: what is seen through that is as sharp as what stands round it
    { name: 'shaft-roof', x: 520, y: 14, alpha: 0.3, pulse: 540, parallax: 0.5 },
    // the evening through the porch he is walking to
    { name: 'roofs-gate-bars', x: 693, y: 99, alpha: 1, pulse: 380, depth: 0.2, parallax: 0.5 },
  ]),
  lights('road', [
    { name: 'roofs-ridge-light', x: 40, y: 115, alpha: 0.7, pulse: 700, depth: 0.15 },
    { name: 'roofs-ridge-light', x: 806, y: 107, alpha: 0.7, pulse: 700, depth: 0.15 },
    { name: 'halo-fire-day', x: 803, y: 74, alpha: 0.8, pulse: 46, depth: 0.3 },
    { name: 'pool-fire-day', x: 803, y: 107, alpha: 1, pulse: 46, depth: 0.3 },
    // the one lamp left in the second bay, and its light on the rain water
    { name: 'pool-lamp-small', x: 581, y: 195, alpha: 0.6, pulse: 90, depth: 0.2 },
    // the candle in the shrine, and the raiders' lamp in the crypt under the floor, which has it twice
    { name: 'halo-candle', x: 482, y: 141, alpha: 0.3, pulse: 70, depth: 0.3 },
    { name: 'halo-candle', x: 317, y: 185, alpha: 0.6, pulse: 84, depth: 0.3 },
    { name: 'pool-candle', x: 317, y: 207, alpha: 0.5, pulse: 37, depth: 0.6 },
    // and the raiders' own by the stones they have roped, under the camp
    { name: 'halo-lamp-small', x: 788, y: 158, alpha: 0.6, pulse: 80, depth: 0.3 },
    { name: 'pool-lamp-small', x: 790, y: 186, alpha: 0.7, pulse: 80, depth: 0.2 },
  ]),
  {
    kind: 'loops',
    plane: 'road',
    loops: ROOFS_LOOPS,
  },
  ...LAST_GALLERY,
  { kind: 'motes', plane: 'front', count: 14, drift: 0.5, top: 20, bottom: 130 },
  {
    kind: 'leaves',
    color: 'dryLeaves',
    plane: 'front',
    count: 9,
    drift: 1,
    wind: 0.6,
    fleck: true,
  },
  // the lamp that lights by itself, once the last raider has fallen
  lights('front', [
    { name: 'flame-lamp-0', x: LAMP.x, y: LAMP.flame - 6, alpha: 1, whenReady: true },
    { name: 'halo-lamp', x: LAMP.x, y: LAMP.flame - 31, alpha: 0.9, whenReady: true },
    { name: 'pool-lamp-small', x: LAMP.x + 5, y: 122, alpha: 0.8, whenReady: true },
  ]),
];
