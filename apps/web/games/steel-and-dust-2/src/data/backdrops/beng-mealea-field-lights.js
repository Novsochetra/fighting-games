import { lights } from './beng-mealea-light.js';

const ROAD = 184;
const row = (rise) => ROAD - rise;

// a beam comes in at `x` on the screen's top and lands 86 further right; its picture is laid by its middle
const beam = (name, x, look = {}) => ({
  name: `field-beam-${name}`,
  x: x + 43,
  y: 0,
  alpha: 0.62,
  pulse: 520,
  depth: 0.28,
  ...look,
});

const pool = (x, rise, look = {}) => ({
  name: 'pool-field',
  x,
  y: row(rise) - 8,
  alpha: 0.75,
  pulse: 520,
  depth: 0.28,
  ...look,
});

const SMALL = { name: 'pool-field-small' };

// what falls between the boards of a deck, from the row under them, breathing with the leaves over it
const stripes = (name, x, y, pulse) => ({
  name: `field-stripes-${name}`,
  x,
  y,
  alpha: 0.95,
  pulse,
  depth: 0.26,
});

export const FIELD_SUN = lights('road', [
  beam('ramp', 38, { pulse: 610 }),
  pool(124, 32, { ...SMALL, alpha: 0.5 }),
  beam('door', 246, { alpha: 0.5 }),
  pool(302, 48, { alpha: 0.5 }),
  // down the great tree's trunk onto the treads by the spring
  beam('court', 563, { alpha: 0.52, pulse: 470 }),
  pool(640, 32, { ...SMALL, alpha: 0.7, pulse: 470 }),
  beam('library', 742, { alpha: 0.5, pulse: 560 }),
  pool(806, 32, { alpha: 0.5, pulse: 560 }),
  beam('pit', 934, { alpha: 0.34, pulse: 640 }),
  pool(1002, -16, { alpha: 0.7, pulse: 640 }),
  // the one strong beam of the last screen strikes the gallery's end beside its door: that is the way on
  beam('late', 1022, { alpha: 0.62, pulse: 700, depth: 0.2 }),
  pool(1112, 64, { ...SMALL, alpha: 0.6, pulse: 700 }),
  // the evening that comes out of that door
  { name: 'field-evening', x: 1106, y: 56, alpha: 0.34, pulse: 460, depth: 0.24 },
  stripes('loading', 220, 141, 430),
  stripes('boards', 308, 149, 570),
  stripes('court', 524, 133, 500),
]);

// the sun through leaves that stir, on the walls behind the fight
const dapple = (frame, x, y) => ({
  name: `dapple-wall-${frame}`,
  x,
  y,
  alpha: 0.4,
  pulse: 260 + frame * 47,
  depth: 0.4,
  sway: { reach: 3, period: 190 + frame * 31 },
});

export const FIELD_DAPPLE = lights('road', [
  dapple(0, 470, 118),
  dapple(1, 700, 88),
  dapple(2, 760, 84),
  dapple(3, 866, 58),
  dapple(1, 296, 64),
]);

// the shade the raiders' boards throw on the old floor (over the court it is dress), and the leaves' on
// their pile of planks
export const FIELD_SHADE = {
  kind: 'loops',
  plane: 'road',
  loops: [
    { frames: ['field-shade-loading'], x: 220, y: 141 },
    { frames: ['field-shade-boards'], x: 308, y: 149 },
    { frames: ['field-shade-leaves'], x: 220, foot: 130 },
  ],
};

export const FIELD_LIGHT_FX = [
  ...['ramp', 'door', 'court', 'library', 'pit', 'late'].map((name) => `field-beam-${name}`),
  ...['loading', 'boards', 'court'].map((name) => `field-stripes-${name}`),
  ...['loading', 'boards'].map((name) => `field-shade-${name}`),
  'field-shade-leaves',
  'field-evening',
  'pool-field',
  'pool-field-small',
];
