import { FIELD_LAMPS } from './beng-mealea-field-lamps.js';
import { FIELD_DAPPLE, FIELD_SHADE, FIELD_SUN } from './beng-mealea-field-lights.js';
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
    motesIn(626, 84, 5),
    motesIn(790, 48, 30),
    motesIn(985, 70, 8),
    motesIn(1006, 118, 41),
    motesIn(1104, 70, 22),
  ],
};

const SWIFTS = numbered('field-swifts', 14);
const BEYOND_THE_DOOR = {
  ...{ frames: [...SWIFTS, ...Array(16).fill(SWIFTS[0])], period: 6 },
  ...{ x: 1105, y: 77, blend: 'source-over' },
};

const painted = { blend: 'source-over', solid: true };
const HORNBILL = numbered('dress/field-hornbill', 6);
const hornbill = (from, to, y, start) => ({
  ...{ frames: HORNBILL, period: 7, parallax: 0.55, ...painted },
  ...{ from, to, y, start, speed: 0.95, every: 1900 },
});

const ON_THE_WING = {
  kind: 'seaTrails',
  color: 'bird',
  plane: 'back',
  trails: [hornbill(-60, 900, 40, 90), hornbill(-96, 864, 54, 90), hornbill(900, -60, 46, 1150)],
};

const BROWSING = [...'000010000533323343343333250001'].map((pose) => `dress/field-deer-${pose}`);
const IN_THE_CLEARING = {
  kind: 'loops',
  plane: 'back',
  loops: [{ frames: BROWSING, x: 171, foot: 181, period: 19, parallax: 0.55 }],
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
    crossing('orange', { from: 800, to: 470, y: 118, start: 1300 }),
    crossing('gold', { from: 1180, to: 830, y: 134, start: 10 }),
    crossing('orange', { from: 830, to: 1180, y: 156, start: 1120 }),
  ],
};

const SILK = numbered('field-silk', 4);
const falling = (name) => numbered(`field-leaf-${name}`, 6);
const LEAVES = {
  ...{ kind: 'leaves', plane: 'front', count: 11, drift: 1, wind: 0.24 },
  pictures: [falling('ochre'), falling('rust'), falling('ochre')],
};
// the great tree's seeds: they sail faster than the leaves and further off, or each would ride beside its leaf
const SEEDS = {
  ...{ kind: 'leaves', plane: 'behind', count: 9, drift: 0.8, wind: 0.45 },
  pictures: [SILK],
};

export const FIELD_AIR = [
  IN_THE_CLEARING,
  ON_THE_WING,
  { kind: 'mist', plane: 'back', y: 150, height: 24, drift: 0.12, strength: 0.16 },
  FIELD_SHADE,
  FIELD_DAPPLE,
  FIELD_SUN,
  ...FIELD_LAMPS,
  { kind: 'loops', plane: 'road', loops: [BEYOND_THE_DOOR] },
  ...FIELD_WATER,
  IN_THE_LIGHT,
  { kind: 'motes', plane: 'front', count: 12, drift: 0.6, top: 40, bottom: 176 },
  LEAVES,
  SEEDS,
  FLUTTERING,
];
