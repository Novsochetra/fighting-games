import {
  CONDUIT_FALLS_FX,
  CURTAIN_FALLS,
  GRIT,
  ROOTFALL,
  RUNNEL,
} from './neak-pean-air-conduit-falls.js';
import {
  CONDUIT_LIGHT_FX,
  DAY,
  NICHES,
  SHELF_LAMP,
  WALLNET,
  WELL_LIPS,
} from './neak-pean-air-conduit-light.js';
import { air, loops, movers, HIDE_TELL } from './neak-pean-air-kit.js';
import { dragonfly, fish, motes, swallow } from './neak-pean-air-life.js';

// each lands on stone or water of its own, `row` where its ring spreads
const DRIPS = [
  { x: 118, y: 40, row: 152 },
  { x: 330, y: 40, row: 120 },
  { x: 448, y: 72, row: 168 },
  { x: 588, y: 32, row: 136 },
  { x: 764, y: 34, row: 140 },
  { x: 793, y: 78, row: 158 },
  { x: 852, y: 24, row: 176 },
  { x: 932, y: 40, row: 120 },
].map(({ row, ...from }) => ({ ...from, fall: row - from.y }));

const LIGHT = [
  // the floor's broken bricks before both edges of the well's water; they sink with the floor on the ride
  { ...loops('front', ...WELL_LIPS), ride: true },
  loops('back', WALLNET, ...NICHES),
  loops('road', ...DAY),
  loops('road', SHELF_LAMP),
];

const WATER = [
  loops('road', ROOTFALL, CURTAIN_FALLS, RUNNEL, GRIT),
  // without `drift` they would hang on the screen and go along with the camera
  { kind: 'trickle', plane: 'road', drift: 1, emitters: DRIPS, drops: true },
  {
    kind: 'puddleRings',
    plane: 'road',
    spots: DRIPS.map(({ x, y, fall }) => ({ x, y: y + fall })),
  },
];

const LIFE = [
  // dust, and only where the day comes in
  movers('over', motes(402, [20, 116], { count: 4, wide: 30 })),
  movers('over', motes(650, [20, 116], { count: 4, wide: 50 })),
  movers('over', motes(856, [30, 120], { count: 4, wide: 30 })),
  movers(
    'road',
    fish('fry', [340, 404], 181, { ticks: 200 }),
    fish('carp-small', [836, 900], 181, { ticks: 340, start: 170 }),
    fish('carp-small', [846, 906], 182, { ticks: 420, start: 20 }),
  ),
  movers(
    'over',
    dragonfly(
      [
        [650, 104],
        [690, 96],
        [672, 118],
      ],
      { kind: 'blue' },
    ),
  ),
  movers('back', swallow([560, 60], [860, 46], { every: 700 })),
];

const played = air([...LIGHT, ...WATER, ...LIFE, HIDE_TELL]);

export const CONDUIT_AIR = {
  ...played,
  fx: [...played.fx, ...CONDUIT_LIGHT_FX, ...CONDUIT_FALLS_FX],
};
