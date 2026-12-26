import { lights } from './beng-mealea-light.js';

const ROAD = 184;
const row = (rise) => ROAD - rise;

// a beam comes in at `x` on the screen's top and lands 86 further right; its picture is laid by its middle
const beam = (name, x, look = {}) => ({
  name: `field-beam-${name}`,
  x: x + 43,
  y: 0,
  alpha: 0.4,
  pulse: 520,
  depth: 0.28,
  ...look,
});

const pool = (x, rise, look = {}) => ({
  name: 'pool-field',
  x,
  y: row(rise) - 8,
  alpha: 0.4,
  pulse: 520,
  depth: 0.28,
  ...look,
});

// one beam on the great thing of each screen: the lone door, the library's door, the stones in the sunken
// court; the one down the great tree is painted
export const FIELD_SUN = lights('road', [
  beam('door', 246),
  pool(302, 48),
  beam('library', 726, { pulse: 560 }),
  pool(790, 32, { pulse: 560 }),
  beam('pit', 934, { alpha: 0.3, pulse: 640 }),
  // the evening that comes out of the door to the roofs
  { name: 'field-evening', x: 1124, y: 60, alpha: 0.3, pulse: 460, depth: 0.24 },
]);

export const FIELD_LIGHT_FX = [
  ...['door', 'library', 'pit'].map((name) => `field-beam-${name}`),
  'field-evening',
  'pool-field',
];
