import { numbered } from './beng-mealea-frames.js';

// what the wind and the light do to the causeway itself, each a picture that plays on its spot. Drawn by
// the scripts of the same names, concepts/stages/beng-mealea/scripts/bm_scene_causeway_<name>.py
const looped = (name, frames, period, place) => ({
  frames: numbered(`moat-${name}`, frames),
  period,
  ...place,
});

const RIPPLE_LIGHT = looped('ripple', 8, 9, { x: 432, y: 150, blend: 'lighter' });

// what grows on the stones and hangs from them, a stretch of the road in each picture, from its left edge
// and as wide as it is (sway, garland)
const swaying = (name, period, [left, width, y = 132]) =>
  looped(name, 6, period, { x: left + (width >> 1), y });

const SWAYING = [
  swaying('sway-stair', 14, [48, 112]),
  swaying('sway-lookout', 17, [224, 126]),
  swaying('sway-pier', 15, [410, 62]),
  swaying('sway-steps', 13, [552, 162]),
  swaying('sway-camp', 16, [766, 178]),
  swaying('roof-green', 15, [460, 192, 42]),
];

// the light of the camp's fire on the paving and of the candles on their stone (fire), and the sun through
// the leaves of the great tree on the bank (dapple)
const glowing = (name, frames, period, [x, y, alpha = 1]) =>
  looped(name, frames, period, { x, y, blend: 'lighter', alpha });

// the gong's own light, thrown on the boards and the water as the sun runs over it: a frame for each of the gong's
const GONG_LIGHT = {
  frames: [0, 0, 0, 0, 1, 2, 3, 4].map((i) => `moat-gong-light-${i}`),
  period: 11,
  x: 989,
  y: 184,
  blend: 'lighter',
  alpha: 0.4,
};

const GLOWING = [
  GONG_LIGHT,
  glowing('firelight', 4, 7, [794, 165, 0.42]),
  glowing('candlelight', 3, 9, [-66, 180]),
  glowing('candlelight', 3, 8, [556, 140]),
  glowing('dapple', 6, 15, [-134, 184]),
];

// the morning comes down past the great tree and through the ruined gate house in broad shafts, in the air
// behind the road
const shaft = (x, period, alpha) => ({
  frames: ['shaft-moat'],
  period,
  x,
  y: 14,
  alpha,
  blend: 'lighter',
});

export const SUN_ROAD = looped('sun-road', 4, 12, { x: 982, y: 143 });

// and one more at the end, down past the outer gate onto the gong: that way lies the temple
export const SHAFTS = [
  shaft(-8, 60, 0.75),
  shaft(70, 60, 0.65),
  shaft(560, 60, 0.8),
  shaft(948, 60, 0.85),
];

const GARLAND = {
  frames: numbered('dress/moat-garland-sway', 6),
  period: 15,
  x: 556,
  y: 98,
};
const HALL_MOTES = looped('hall-motes', 4, 19, { x: 556, y: 99 });

export const IN_THE_HALL = [HALL_MOTES, GARLAND];

export const ROAD_LOOPS = [RIPPLE_LIGHT, ...SWAYING, ...GLOWING];

// dark plants at the foot of the screen, before the road, clear of the buffalo, the slabs one wades over and the gong (front)
const before = (kind, x, period) =>
  looped(`front-${kind}`, 6, period, { parallax: 1.25, x, foot: 216 });

export const FRONT_LOOPS = [
  before('grass', 88, 17),
  before('reeds', 112, 13),
  before('lotus', 598, 19),
  before('short', 722, 12),
  before('reeds', 872, 14),
  before('grass', 896, 18),
  before('short', 1052, 13),
  before('lotus', 1256, 20),
];
