import { VILLAGE_FAR, VILLAGE_FAR_FX } from './phnom-da-air-village-far.js';
import { VILLAGE_LAMPS, VILLAGE_LAMPS_FX } from './phnom-da-air-village-lamps.js';
import { VILLAGE_RUNOFF, VILLAGE_SPOUTS, VILLAGE_WATER_FX } from './phnom-da-air-village-water.js';
import { VILLAGE_WIND, VILLAGE_WIND_FX } from './phnom-da-air-village-wind.js';
import { FLOCK } from './phnom-da-flock.js';

const LEFT = -150;
const RIGHT = 1302;

const named = (name, count = 4) => Array.from({ length: count }, (_, i) => `dress/${name}-${i}`);

const rainOver = (from, to, share, feather = 0) => [
  {
    kind: 'rainSpan',
    plane: 'back',
    from,
    to,
    count: Math.round(60 * share),
    speed: 3,
    length: 10,
    drift: 0.5,
    lean: 1,
    feather,
  },
  {
    kind: 'rainSpan',
    plane: 'front',
    from,
    to,
    count: Math.round(64 * share),
    speed: 4.2,
    length: 13,
    drift: 1.2,
    lean: 1,
    feather,
  },
];

// what swims through the village under its floors: the buffalo and her calf under the market, whose
// lamp shows them, the ducks nobody has fed, a snake
const SWIMMERS = [
  {
    frames: named('village/cow-swim'),
    period: 14,
    from: 244,
    to: 92,
    speed: 0.2,
    rest: 200,
    paces: true,
    sink: 1,
    bob: 1,
    bobPeriod: 140,
    wake: 30,
    followers: [{ frames: named('village/calf-paddle'), behind: 60 }],
  },
  {
    frames: named('duck'),
    period: 14,
    from: 1000,
    to: 1130,
    speed: 0.12,
    rest: 140,
    paces: true,
    sink: 2,
    wake: 14,
    followers: [{ frames: named('ducklings'), behind: 38 }],
  },
  { frames: named('snake', 3), period: 10, from: 860, to: 700, speed: 0.3, every: 1900, sink: 1 },
  { frames: ['drift-leaves'], from: -120, to: 420, speed: 0.15, every: 3900, sink: 1 },
  { frames: ['drift-pod'], from: 240, to: 900, speed: 0.13, every: 5200, start: 900, sink: 1 },
];

const swimming = (plane, part) => ({ kind: 'swimmers', plane, part, swimmers: SWIMMERS });

const HEARTH = {
  frames: [0, 1, 2, 3].map((frame) => `dress/village/hearth-${frame}`),
  x: 490,
  foot: 131,
  period: 6,
};

// the storm still far off, which the next zone's road goes in under
const FAR_FLASH = {
  kind: 'cloudFlash',
  plane: 'back',
  period: 1500,
  soft: true,
  x: 60,
  y: -22,
  width: 264,
  height: 96,
  alpha: 0.6,
  wash: 0.05,
  sprite: 'cut-flash',
};

export const VILLAGE_AIR = {
  ambient: [
    ...rainOver(LEFT, RIGHT, 0.55),
    ...rainOver(200, RIGHT, 0.45, 200),
    { kind: 'mist', plane: 'back', y: 166, height: 14, drift: 0.3, strength: 0.4 },
    { ...FLOCK, period: 1300, y: 28 },
    VILLAGE_FAR,
    {
      kind: 'loops',
      plane: 'road',
      loops: [HEARTH, ...VILLAGE_SPOUTS, ...VILLAGE_WIND],
    },
    { kind: 'steamWisps', plane: 'road', emitters: [{ x: 74, y: 121 }], alpha: 0.6 },
    FAR_FLASH,
    swimming('road', 'body'),
    ...VILLAGE_LAMPS,
    { kind: 'loops', plane: 'front', loops: VILLAGE_RUNOFF },
    swimming('front', 'wake'),
    { kind: 'rainSplashes', plane: 'front', from: LEFT, to: RIGHT, count: 15 },
    { kind: 'hideTell', plane: 'front' },
  ],
  fx: [
    ...named('village/hearth'),
    ...named('village/cow-swim'),
    ...named('village/calf-paddle'),
    ...named('duck'),
    ...named('ducklings'),
    ...named('snake', 3),
    ...VILLAGE_WATER_FX,
    ...VILLAGE_LAMPS_FX,
    ...VILLAGE_WIND_FX,
    ...VILLAGE_FAR_FX,
  ],
};
