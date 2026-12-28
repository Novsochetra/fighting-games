import { LIGHT } from './banteay-chhmar-light.js';
import { FLECKS } from './banteay-chhmar-flecks.js';

// `from`: the bite at which it comes out
const STARS = [
  { x: 262, y: 60, planet: true, large: true, from: 0.74 },
  { x: 62, y: 84, planet: true, from: 0.82 },
  { x: 228, y: 74, bright: true, from: 0.86 },
  { x: 176, y: 58, bright: true, from: 0.88 },
  { x: 292, y: 78, from: 0.89 },
  { x: 322, y: 60, bright: true, from: 0.9 },
  { x: 204, y: 90, from: 0.91 },
  { x: 30, y: 62, bright: true, from: 0.91 },
  { x: 352, y: 74, from: 0.92 },
  { x: 154, y: 84, from: 0.93 },
  { x: 246, y: 88, from: 0.94 },
  { x: 88, y: 58, from: 0.95 },
];

// the sun of the road. Its phase goes from 0, whole, by 1, gone, to 2, whole again; a zone says how much of it is
// gone from its start to its end (`bite`, begun only `after` a share of the way), what thin clouds pass before it
// (`streaks`), where the spots of light lie (`flecks`) and how its raiders are lit (`raiders`)
const ECLIPSE = {
  sun: { x: 118, y: 68, radius: 13 },
  light: LIGHT,
  stars: STARS,
  // its foot, how far it goes on under it, and the bites between which it comes out
  // the plate paints its own amber: this only warms it
  horizon: { row: 100, below: 48, cover: 0.5, from: 0.9, to: 0.99 },
  // the sky that comes back with the sun, between two phases
  newDay: { scene: 'baray', from: 1.05, to: 1.6 },
  zones: {
    baray: {
      bite: [0, 0.22],
      after: 0.42,
      flecks: FLECKS.baray,
      streaks: [
        { x: 40, y: 73, width: 62, rows: 3, speed: 0.02 },
        { x: 250, y: 60, width: 48, rows: 2, speed: 0.016 },
      ],
    },
    causeway: {
      bite: [0.22, 0.38],
      flecks: FLECKS.causeway,
      streaks: [
        { x: 120, y: 75, width: 74, rows: 3, speed: 0.018 },
        { x: 290, y: 58, width: 58, rows: 3, speed: 0.024 },
      ],
    },
    moat: { bite: [0.38, 0.5], streaks: [{ x: 60, y: 62, width: 82, rows: 3, speed: 0.02 }] },
    gallery: {
      bite: [0.5, 0.64],
      flecks: FLECKS.gallery,
      streaks: [
        { x: 130, y: 76, width: 86, rows: 4, speed: 0.022 },
        { x: 320, y: 62, width: 60, rows: 3, speed: 0.018 },
      ],
    },
    yard: {
      bite: [0.68, 0.8],
      flecks: FLECKS.yard,
      streaks: [{ x: 90, y: 74, width: 70, rows: 3, speed: 0.02 }],
    },
    heart: {
      bite: [0.82, 0.92],
      flecks: FLECKS.heart,
      streaks: [{ x: 150, y: 79, width: 58, rows: 2, speed: 0.014 }],
      raiders: { tint: ['teal', 0.12], rim: 'bronze' },
    },
    sanctuary: { bite: [1, 1], raiders: { tint: ['bronze', 0.1], rim: 'bronze' } },
  },
};

export const BANTEAY_CHHMAR_ECLIPSE = { eclipse: ECLIPSE };
