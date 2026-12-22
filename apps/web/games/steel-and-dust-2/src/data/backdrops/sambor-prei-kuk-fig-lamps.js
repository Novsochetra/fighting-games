import {
  candleLight,
  candlesLight,
  fireLight,
  lampsBehind,
  lampsOf,
  lanternLight,
  lanternPostLight,
  nicheLight,
  torchLight,
} from './sambor-prei-kuk-lamps.js';

// x from the zone's left wall, rows from the top of the screen (184 less the rise)

// a lamp's light lies on the water under it, broken by the ripples
const onWater = (x, alpha = 0.5) => ({ name: 'pool-lamp', x, y: 197, alpha, flicker: 0.35 });

const PAVING = [
  ...lanternPostLight(14, 120, 0.6),
  ...nicheLight(39, 148, 0.7),
  ...candlesLight(62, 120, 0.5),
];

// the day falls slanting through the gap in the undercroft's roof (sp_zone_fig_gap_day.py), behind the
// fight, or it bleaches whoever is in it; its pool lies before them, as the pit's does (`pitDay`)
export const GAP_DAY = lampsBehind([
  { name: 'fi-gap-day', x: 180, y: -12, alpha: 0.5, flicker: 0.05 },
]);

const DAY = [
  { name: 'pool-day', x: 206, y: 176, width: 34, height: 5, alpha: 0.6, flicker: 0.05 },
  { name: 'motes-a', x: 340, y: 54, alpha: 0.5, flicker: 0.3 },
  { name: 'pool-day', x: 338, y: 183, width: 64, height: 5, alpha: 0.6, flicker: 0.05 },
];

const UNDERCROFT = [
  ...nicheLight(265, 168, 0.22),
  ...candlesLight(138, 200, 0.5),
  ...candleLight(282, 200),
];

// the plinth's candles, and the one in the split's rock, whose light lies on the seep under it
const PLINTH = [
  ...candlesLight(474, 136, 0.6),
  { name: 'halo-lamp', x: 492, y: 156, alpha: 0.45, flicker: 0.2 },
  { name: 'water-wash', x: 494, y: 172, alpha: 0.3, flicker: 0.2 },
  { name: 'glint-row', x: 470, y: 198, alpha: 0.5, flicker: 0.4 },
  onWater(494, 0.36),
  onWater(430, 0.3),
];

const SPLIT = [
  { name: 'halo-lamp', x: 604, y: 147, alpha: 0.42, flicker: 0.2 },
  { name: 'water-wash', x: 594, y: 170, alpha: 0.4, flicker: 0.2 },
  { name: 'glint-row', x: 536, y: 198, alpha: 0.6, flicker: 0.4 },
  { name: 'glint-row', x: 592, y: 203, alpha: 0.5, flicker: 0.4 },
  // over the one straight joint of the drowned brick
  { name: 'glint-row', x: 568, y: 206, alpha: 0.5, flicker: 0.3 },
  onWater(600, 0.34),
];

const [FIRE_WASH, FIRE_HALO, FIRE_POOL] = fireLight(884, 152, 0.6);

// the fire lights the wood behind its bowl, as over it the clay was as bright as the flame
export const CAMP_FIRE = { ...lampsOf([FIRE_WASH, FIRE_HALO]), plane: 'back' };

const CAMP = [
  ...torchLight(684, 136, 0.6),
  FIRE_POOL,
  ...lanternLight(810, 161, 0.6),
  ...candleLight(726, 200, 0.6),
];

// the lamp in the enclosure's niche, and dust sifting out of its cracks over the floor that gives
const trickle = (x, y) => ({ name: 'dust-trickle', x, y, alpha: 0.36, pulse: 150 + x / 10 });

const ENCLOSURE = [
  { name: 'halo-lamp', x: 999, y: 135, alpha: 0.6, flicker: 0.16 },
  { name: 'shaft-short', x: 1012, y: 176, width: 34, height: 48, alpha: 0.4, flicker: 0.08 },
  trickle(962, 112),
  trickle(1032, 112),
  trickle(1076, 138),
];

export const FIG_LAMPS = lampsOf([
  ...PAVING,
  ...DAY,
  ...UNDERCROFT,
  ...PLINTH,
  ...SPLIT,
  ...CAMP,
  ...ENCLOSURE,
]);
