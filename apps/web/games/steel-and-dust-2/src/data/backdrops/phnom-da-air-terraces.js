import { TERRACES_LIFE, TERRACES_LIFE_FX } from './phnom-da-air-terraces-life.js';
import {
  HALOS,
  HOIST_LAMP,
  ROOTED,
  SMOKE,
  TERRACES_PARTS_FX,
} from './phnom-da-air-terraces-parts.js';
import {
  FALLS,
  ON_THE_WATER,
  STAIRS,
  TERRACES_WATER_FX,
  UNDER_THE_HOIST,
  WATER_LIGHT,
} from './phnom-da-air-terraces-water.js';
import { FLOCK } from './phnom-da-flock.js';

const LEFT = -150;
const DRY = 900;

const rainOver = (from, to, share, feather) => [
  {
    kind: 'rainSpan',
    plane: 'back',
    from,
    to,
    count: Math.round(56 * share),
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
    count: Math.round(60 * share),
    speed: 4.2,
    length: 13,
    drift: 1.2,
    lean: 1,
    feather,
  },
];

// the cloud tears from the left: a fan of sun over the plain, then one long shaft on the last wall
const DAY = {
  kind: 'lightSprites',
  plane: 'back',
  lights: [
    { name: 'sun-fan', x: 160, y: 0, alpha: 0.24, pulse: 420, parallax: 0 },
    { name: 'shaft-gold-a', x: 420, y: 44, alpha: 0.42, pulse: 360, parallax: 0.3 },
    { name: 'shaft-gold-b', x: 330, y: 70, alpha: 0.3, pulse: 300, parallax: 0.25 },
  ],
};

// where the sun comes down: first on the blind door, then on the last wall, the scaffold and the
// terrace's end
const GOLD = {
  kind: 'lightSprites',
  plane: 'road',
  lights: [
    { name: 'terraces/door-shaft', x: 621, y: 0, alpha: 0.9, pulse: 240 },
    { name: 'terraces/long-shaft', x: 980, y: 20, alpha: 0.9 },
  ],
};

const MOTES = Array.from({ length: 12 }, (_, frame) => `terraces/motes-${frame}`);

// dust and the last drops, drifting down the shaft
const DRIFTING = {
  kind: 'loops',
  plane: 'road',
  loops: [{ frames: MOTES, x: 621, y: 0, period: 22, blend: 'lighter' }],
};

export const TERRACES_AIR = {
  ambient: [
    ...rainOver(LEFT, DRY, 0.28, 260),
    ...rainOver(LEFT, 420, 0.4, 200),
    DAY,
    { ...FLOCK, period: 1500, y: 58 },
    { kind: 'mist', plane: 'back', y: 160, height: 14, drift: 0.3, strength: 0.35 },
    { kind: 'loops', plane: 'road', loops: [...ROOTED, ...STAIRS, ...FALLS, SMOKE] },
    ...TERRACES_LIFE,
    WATER_LIGHT,
    GOLD,
    DRIFTING,
    HALOS,
    { kind: 'loops', plane: 'front', loops: UNDER_THE_HOIST },
    ON_THE_WATER,
    { kind: 'rainSplashes', plane: 'front', from: LEFT, to: 560, count: 9 },
    { kind: 'glints', plane: 'front', drift: 1, count: 12, top: 202, bottom: 213 },
    {
      kind: 'leaves',
      plane: 'front',
      count: 7,
      drift: 1,
      wind: 0.6,
      color: 'petals',
    },
    ...HOIST_LAMP,
    { kind: 'hideTell', plane: 'front' },
  ],
  fx: [
    ...TERRACES_LIFE_FX,
    ...TERRACES_PARTS_FX,
    ...TERRACES_WATER_FX,
    ...MOTES,
    'terraces/door-shaft',
    'terraces/long-shaft',
  ],
};
