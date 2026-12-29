import { flock } from './phnom-banan-air-birds.js';
import { air, frames, HIDE_TELL, loops, movers, row } from './phnom-banan-air-kit.js';
import { motes } from './phnom-banan-air-light.js';
import { bat, fireflies, litter } from './phnom-banan-air-small.js';
import { EVENING_RIBBON, RIBBON_FX } from './phnom-banan-stream.js';

// a long low light of the evening, its middle on column x
const lastLight = (name, x, y, alpha) => ({
  frames: [`air-ray-${name}`],
  period: 1,
  blend: 'lighter',
  ...{ x, y, alpha },
});

const made = air(
  [
    movers(
      'back',
      motes('', 40, [72, 140], { count: 7, wide: 110 }),
      fireflies([14, 370], [86, 140], { count: 7, start: 60 }),
      bat([420, 70], [-30, 104], { every: 840, start: 260 }),
    ),
    movers(
      'road',
      litter([30, 140], [58, row(32) - 1], { kind: 'petal', count: 3, lies: true }),
      litter([250, 340], [72, row(32) - 1], { kind: 'leaf-dry', count: 2, start: 700, lies: true }),
    ),
    movers('front', fireflies([30, 356], [124, 196], { count: 5, start: 190 })),
    HIDE_TELL,
  ],
  {
    // the last long light lies on the air over the plain, never on the towers' dark sides
    'evening-five': [
      loops('back', lastLight('evening-long', 92, 58, 0.6), lastLight('evening', 171, 92, 0.5)),
      movers('back', flock([424, 88], [-40, 66], { count: 5, every: 1900, start: 500 })),
      EVENING_RIBBON,
    ],
  },
);

// a lamp in each of the five doorways, once the boss has fallen
const LAMPS = { frames: frames('tower-lamps', 4), period: 11, x: 148, y: 100 };

export const TOWERS_AIR = {
  ...made,
  // the dust of the hoist's fall is the bats' own smoke
  fx: [...made.fx, ...RIBBON_FX, ...LAMPS.frames, 'smoke-cloud'],
  afterBoss: [loops('back', LAMPS)],
};
