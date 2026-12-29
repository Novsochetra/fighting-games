import { hopper } from './phnom-banan-air-frog.js';
import { air, HIDE_TELL, lights, loops, movers, row } from './phnom-banan-air-kit.js';
import { dapple, glowing, motes, shaft, smoke } from './phnom-banan-air-light.js';
import { STAIR_BIRDS, STAIR_LIFE } from './phnom-banan-air-stair-life.js';
import { drips, paintedFall } from './phnom-banan-air-water.js';
import { GONG_WISP, RIBBON_FX } from './phnom-banan-stream.js';

const POND = 196;

// from the pool's edge up a step of the stair and back
const FROG = hopper(
  'frog',
  [
    [548, row(8)],
    [564, row(24)],
  ],
  { start: 40 },
);

const DRIPS = drips([
  [268, [150, POND], { every: 240, start: 30 }],
  [392, [152, POND], { every: 320, start: 170 }],
  [1090, [150, POND], { every: 280, start: 90 }],
]);

const made = air(
  [
    lights(
      'back',
      shaft('gold', 22, 30, { alpha: 0.6 }),
      shaft('gold-thin', 236, -8, { alpha: 0.6, pulse: 640 }),
      shaft('gold', 470, -8, { alpha: 0.55, pulse: 580 }),
      shaft('gold', 654, 60, { alpha: 0.7, pulse: 500 }),
      shaft('gold-thin', 936, 34, { alpha: 0.55, pulse: 730 }),
      shaft('gold', 1166, 8, { alpha: 0.6, pulse: 610 }),
    ),
    lights(
      'road',
      glowing('halo-honey', 309, 177, { flicker: 0.14, alpha: 0.9 }),
      glowing('halo-honey', 1202, 162, { flicker: 0.14, alpha: 0.8 }),
    ),
    loops(
      'road',
      paintedFall(443, 199, { size: 'slim', phase: 2 }),
      paintedFall(986, 199, { size: 'slim', phase: 5 }),
      smoke(1220, 46, { alpha: 0.6 }),
      [
        dapple(84, row(0)),
        dapple(248, row(48), { kind: 'b', phase: 3 }),
        dapple(338, row(48), { phase: 6 }),
        dapple(668, row(48), { kind: 'b', phase: 1 }),
        dapple(716, row(48), { phase: 4 }),
        dapple(1108, row(64), { kind: 'b', phase: 5 }),
      ],
      DRIPS.beads,
    ),
    loops('road', FROG.sits),
    movers('road', DRIPS.drops, FROG.hops),
    movers(
      'back',
      motes('', 56, [80, 170], { count: 9, wide: 56 }),
      motes('', 270, [80, 130], { count: 6, wide: 34 }),
      motes('', 690, [70, 134], { count: 10, wide: 60 }),
      motes('', 1200, [48, 110], { count: 8, wide: 56 }),
    ),
    ...STAIR_LIFE,
    HIDE_TELL,
  ],
  { 'stair-towers': [GONG_WISP], 'st-far': STAIR_BIRDS },
);

export const STAIR_AIR = { ...made, fx: [...made.fx, ...RIBBON_FX] };
