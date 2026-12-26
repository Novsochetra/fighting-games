import { landingWater } from './beng-mealea-crossing-landing.js';
import { FIELD_LAMPS } from './beng-mealea-field-lamps.js';
import { FIELD_SUN } from './beng-mealea-field-lights.js';
import { FIELD_WATER } from './beng-mealea-field-water.js';
import { numbered } from './beng-mealea-frames.js';

const MOTES = numbered('motes-gold', 4);
const motesIn = (x, y, phase) => ({
  frames: MOTES,
  x,
  y,
  period: 13,
  phase,
  blend: 'lighter',
  alpha: 0.8,
});

const IN_THE_LIGHT = {
  kind: 'loops',
  plane: 'front',
  loops: [
    motesIn(290, 34, 0),
    motesIn(596, 26, 17),
    motesIn(790, 48, 30),
    motesIn(985, 70, 8),
    motesIn(1124, 90, 22),
  ],
};

const painted = { blend: 'source-over', solid: true };
// a few egrets go over behind the trees
const egrets = (from, to, y, start) => ({
  ...{ frames: numbered('crossing-egrets', 4), period: 8, parallax: 0.55, ...painted },
  ...{ from, to, y, start, speed: 0.7, every: 3400 },
});

const ON_THE_WING = {
  kind: 'seaTrails',
  color: 'bird',
  plane: 'back',
  trails: [egrets(-80, 900, 62, 90), egrets(900, -80, 70, 1790)],
};

// two or three butterflies cross the court and the terrace, each on its own way there and back. They and the
// silk go by behind whoever fights: a pale thing before one looks like a hit
const crossing = (ink, trail) => ({
  ...{ frames: numbered(`field-flutter-${ink}`, 8), period: 5, ...painted },
  ...{ speed: 0.42, every: 2300, ...trail },
});
const FLUTTERING = {
  kind: 'seaTrails',
  color: 'bird',
  plane: 'behind',
  trails: [
    crossing('gold', { from: 40, to: 420, y: 128, start: 40 }),
    crossing('gold', { from: 420, to: 40, y: 150, start: 1180 }),
    crossing('orange', { from: 470, to: 800, y: 158, start: 200 }),
    crossing('gold', { from: 1180, to: 830, y: 134, start: 10 }),
  ],
};

const SILK = numbered('field-silk', 4);
const falling = (name) => numbered(`field-leaf-${name}`, 6);
const LEAVES = {
  ...{ kind: 'leaves', plane: 'front', count: 5, drift: 1, wind: 0.24 },
  pictures: [falling('ochre'), falling('rust'), falling('ochre')],
};
// the great tree's seeds: they sail faster than the leaves and further off, or each would ride beside its leaf
const SEEDS = {
  ...{ kind: 'leaves', plane: 'behind', count: 3, drift: 0.8, wind: 0.45 },
  pictures: [SILK],
};

export const FIELD_AIR = [
  // the crossing's zone and the road after it
  landingWater(1068),
  ON_THE_WING,
  FIELD_SUN,
  ...FIELD_LAMPS,
  ...FIELD_WATER,
  IN_THE_LIGHT,
  { kind: 'motes', plane: 'front', count: 7, drift: 0.6, top: 40, bottom: 176 },
  LEAVES,
  SEEDS,
  FLUTTERING,
];
