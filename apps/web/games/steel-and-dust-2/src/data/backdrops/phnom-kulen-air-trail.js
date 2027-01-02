import { perchesOn } from './phnom-kulen-scene-make.js';

const LEFT = -300;
const fx = (name) => `pk2-trail-${name}`;

const EATS = fx('macaque-eats');
const LOOKS = fx('macaque-looks');
const HANGS = fx('macaque-hangs');
const LIZARD = fx('lizard');
const SITS = fx('hornbill');
const BEATS = [fx('hornbill-up'), fx('hornbill-down')];

const ANIMALS = [
  { x: 371, foot: 55, frames: [EATS, EATS, EATS, LOOKS, EATS, LOOKS, LOOKS], period: 70 },
  {
    x: 1150,
    foot: 105,
    frames: [SITS],
    flees: { near: 74, frames: BEATS, period: 9, vx: 1.5, vy: 0.9, ticks: 210 },
  },
  { x: 1265, foot: 109, frames: [LIZARD] },
  { x: 1530, foot: 113, frames: [HANGS] },
];

// between the trees half way and the ones by the road, the mist lies thickest at their feet
export const AIR_UNDER_THE_TREES = [
  { kind: 'mist', y: 138, height: 78, drift: 0.3, strength: 1.5 },
  { kind: 'mist', y: 96, height: 120, drift: 0.24, strength: 0.7 },
];

export const TRAIL_AIR = [
  {
    kind: 'shafts',
    plane: 'back',
    world: true,
    slope: -0.34,
    shafts: perchesOn(LEFT, [
      { x: 250, width: 12 },
      { x: 276, width: 6 },
      { x: 860, width: 10 },
      { x: 1190, width: 8 },
      { x: 1700, width: 12 },
    ]),
  },
  { kind: 'bcPerch', plane: 'road', perches: perchesOn(LEFT, ANIMALS) },
  { kind: 'leaves', plane: 'back', count: 5, drift: 1, wind: 0.14, shapes: 'leaves' },
  { kind: 'motes', plane: 'front', count: 14, drift: 0.95, top: 40, bottom: 176 },
];

export const TRAIL_FX = [EATS, LOOKS, HANGS, LIZARD, SITS, ...BEATS];
