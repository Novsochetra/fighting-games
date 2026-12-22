import { CANAL_FLOCKS } from './phnom-da-air-canal-flocks.js';
import { CANAL_AFLOAT, CANAL_LIFE, FLOATING } from './phnom-da-air-canal-drift.js';
import { CANAL_GLINTS, GLINT_SPRITES } from './phnom-da-air-canal-glints.js';
import { CANAL_LAMPS, LAMP_SPRITES } from './phnom-da-air-canal-lamps.js';
import { CANAL_MIRRORS, MIRROR_SPRITES } from './phnom-da-air-canal-mirrors.js';
import { CANAL_PILES, PILE_SPRITES } from './phnom-da-air-canal-piles.js';
import { CANAL_RINGS, RINGS } from './phnom-da-air-canal-rings.js';
import { CANAL_SWINGS, SWING_SPRITES } from './phnom-da-air-canal-swings.js';

const playing = (name, count = 4) =>
  Array.from({ length: count }, (_, frame) => `${name}-${frame}`);

// the storm comes over the canal from the left as he crosses: its edge overtakes the ferry with the
// painted front (`canal-squall`, its parallax), and the rain behind it thickens as it goes
const STORM = { from: -4000, parallax: -0.89, lean: 1 };

const rainBehind = ({ to, share, feather, ...place }) => [
  {
    kind: 'rainSpan',
    plane: 'back',
    count: Math.round(60 * share),
    speed: 3,
    length: 10,
    drift: 0.5,
    ...STORM,
    ...place,
    to,
    feather,
  },
  {
    kind: 'rainSpan',
    plane: 'front',
    count: Math.round(70 * share),
    speed: 4.2,
    length: 14,
    drift: 1.2,
    ...STORM,
    ...place,
    to,
    feather,
  },
];

// every splash effect drops its rings on the same spots, so the rain grows by stretches, each with
// more drops than the one before it, not by laying one over another
const splashes = ([from, to, count]) => ({ kind: 'rainSplashes', plane: 'front', from, to, count });
const DOWNPOUR = [
  [150, 420, 8],
  [420, 620, 14],
  [620, 860, 24],
  [860, 1500, 34],
].map(splashes);

// and its drops ring all over the open water: on the far rows behind all that stands in it, then behind
// the boats, and on the near ones before them, the heavier the further the ferry has gone into the storm
const RINGS_OPEN = [
  { plane: 'back', count: 12, rows: [179, 188], parallax: [0.5, 0.9] },
  { plane: 'road', count: 12, rows: [189, 195], parallax: [0.9, 0.98] },
  { plane: 'front', count: 14, rows: [198, 213], parallax: [1, 1.2] },
].map((rings) => ({ kind: 'dropRings', comesOn: [60, 520], ...rings }));

// banks of spray that the rain beats off the water, drifting on before the wind
const MIST_BANKS = [
  { from: 500, to: 1060, start: 0, name: 'mist-0', row: 188, parallax: 0.55, alpha: 0.7 },
  { from: 540, to: 1100, start: -2300, name: 'mist-1', row: 186, parallax: 0.55, alpha: 0.75 },
  { from: 420, to: 1000, start: -1200, name: 'mist-1', row: 182, parallax: 0.5, alpha: 0.6 },
].map(({ name, ...bank }) => ({ ...bank, frames: [name], speed: 0.16, fade: 130 }));

// leaves the storm has torn off, over and over in the wind, well above the fight
const TORN = [
  { row: 74, start: 0, parallax: 0.8 },
  { row: 112, start: -260, parallax: 0.9 },
  { row: 96, start: -470, parallax: 0.7 },
].map((leaf) => ({
  ...leaf,
  frames: playing('canal-leaf'),
  period: 8,
  from: 40,
  to: 1300,
  speed: 2.4,
  every: 700,
  fade: 30,
}));

export const CANAL_AIR = {
  ambient: [
    {
      kind: 'swallows',
      plane: 'back',
      count: 7,
      frames: playing('canal-swallow', 2),
      row: 160,
      low: 3,
      high: 64,
      speed: 1.2,
      // they hunt over the whole canal, well beyond the fight, and the ferry sails by them
      reach: [-80, 760],
      parallax: 0.42,
    },
    { kind: 'swimmers', plane: 'back', swimmers: MIST_BANKS },
    { kind: 'swimmers', plane: 'back', swimmers: TORN },
    CANAL_FLOCKS.ambient,
    { kind: 'swimmers', plane: 'road', swimmers: CANAL_LIFE },
    ...CANAL_MIRRORS,
    ...CANAL_SWINGS,
    ...CANAL_LAMPS,
    ...CANAL_GLINTS,
    CANAL_PILES,
    ...CANAL_RINGS,
    { kind: 'swimmers', plane: 'front', swimmers: CANAL_AFLOAT },
    ...rainBehind({ to: -60, share: 0.45, feather: 160 }),
    ...rainBehind({ to: -260, share: 0.6, feather: 240 }),
    ...rainBehind({ from: 760, to: 1700, parallax: 1, share: 0.4, feather: 240 }),
    ...DOWNPOUR,
    ...RINGS_OPEN,
  ],
  fx: [
    ...CANAL_FLOCKS.fx,
    ...SWING_SPRITES,
    ...LAMP_SPRITES,
    ...GLINT_SPRITES,
    ...RINGS,
    ...MIRROR_SPRITES,
    ...PILE_SPRITES,
    ...FLOATING,
    ...playing('canal-swallow', 2),
    ...playing('canal-leaf'),
  ],
};
