import { candleLight, candlesLight, lampsOf } from './sambor-prei-kuk-lamps.js';
import { TERRACE_DOVES, dove } from './sambor-prei-kuk-terrace-doves.js';
import { BUTTERFLIES } from './sambor-prei-kuk-wings.js';

const HOT_WIND = { kind: 'gusts', plane: 'back', color: 'windStreaks', drift: 1 };
const GRIT = { kind: 'sandDrift', plane: 'front', drift: 1, top: 164, bottom: 188 };
// the candles' and the joss sticks' smoke, bent over by the hot wind
const SMOKE = { kind: 'smoke', plane: 'back', drift: 1, lean: 1 };

export const TERRACE_AIR = [
  TERRACE_DOVES,
  {
    kind: 'lightSprites',
    plane: 'back',
    lights: [{ name: 'noon-fall', x: 116, y: 0, alpha: 0.12, pulse: 620 }],
  },
  { ...HOT_WIND, count: 9, speed: -2, length: 30, top: 30, bottom: 150, alpha: 0.16 },
  // the paving's heat rising over the flags between the lions
  {
    kind: 'shimmer',
    plane: 'back',
    drift: 1,
    width: 70,
    height: 26,
    emitters: [{ x: 186, y: 182 }],
  },
  {
    ...SMOKE,
    emitters: [
      { x: 184, y: 166 },
      { x: 164, y: 161 },
      { x: 124, y: 159 },
    ],
  },
  // dust running from the gateway's cracked lintel, where the fig's roots have it
  { kind: 'trickle', plane: 'back', drift: 1, emitters: [{ x: 228, y: 116, fall: 66 }] },
  { kind: 'motes', plane: 'back', count: 14, drift: 0.4, top: 40, bottom: 170 },
  { kind: 'motes', plane: 'front', count: 12, drift: 1, top: 40, bottom: 180 },
  { kind: 'leaves', plane: 'front', count: 7, drift: 1, wind: 0.3, fleck: true },
  { ...GRIT, count: 10, wind: 0.5 },
  // the candles at the gate between the lions, and the one in the niche under the pavilion
  lampsOf([...candlesLight(186, 175, 0.5), ...candleLight(350, 216, 0.5)]),
  // a lamp burning low deep in the pavilion's doorway, its light on the jamb and the sill, motes in it
  {
    kind: 'lightSprites',
    plane: 'front',
    lights: [
      { name: 'halo-lamp', x: 352, y: 122, alpha: 0.38, flicker: 0.1 },
      { name: 'candle-halo', x: 349, y: 112, alpha: 0.5, flicker: 0.14 },
      { name: 'pool-lamp', x: 352, y: 147, alpha: 0.45, flicker: 0.1 },
    ],
  },
  {
    kind: 'coneMotes',
    plane: 'front',
    drift: 1,
    count: 4,
    cones: [{ x: 352, top: 114, bottom: 150, width: 9 }],
  },
];

// a roll of the flags' own dust, run across the whole screen low along their lip, no higher than a
// fighter's feet
const gustRoll = (start, { speed = 3.4, y = 168 } = {}) => ({
  sprite: 'te-gust-0',
  frames: ['te-gust-0', 'te-gust-1', 'te-gust-2', 'te-gust-3'],
  period: 6,
  blend: 'source-over',
  solid: true,
  every: 420,
  from: -60,
  to: 450,
  y,
  start,
  speed,
});

// the fight turns: the wind gets up, the terrace's own dust flies, and every few seconds a gust rolls
// more of it over the flags, but for the trial of the stair
export const TERRACE_WIND = [
  // the sun comes down onto the tower's left faces
  {
    kind: 'lightSprites',
    plane: 'back',
    turns: true,
    lights: [{ name: 'te-gold', x: 186, y: 28, alpha: 0.85, flicker: 0.04 }],
  },
  {
    kind: 'seaTrails',
    plane: 'front',
    color: 'bird',
    hushes: true,
    trails: [gustRoll(20), gustRoll(50, { speed: 3.8, y: 171 }), gustRoll(230)],
  },
  {
    kind: 'seaTrails',
    plane: 'back',
    color: 'bird',
    hushes: true,
    trails: [gustRoll(4, { speed: 2.6, y: 150 }), gustRoll(214, { speed: 2.6, y: 150 })],
  },
  { ...HOT_WIND, count: 26, speed: -5, length: 52, top: 20, bottom: 178, alpha: 0.46 },
  { ...GRIT, count: 40, wind: 2.4 },
  { kind: 'leaves', plane: 'front', count: 18, drift: 1, wind: 1.9, fleck: true },
];

const DOVES = {
  kind: 'seaTrails',
  plane: 'back',
  color: 'bird',
  trails: [
    dove(-30, 420, 52, { start: 40 }),
    dove(-52, 420, 64, { start: 52 }),
    dove(-40, 420, 40, { start: 74 }),
    dove(420, -40, 78, { start: 480, speed: 0.9 }),
    dove(440, -40, 68, { start: 500, speed: 0.9 }),
  ],
};

// the lamp somebody has lit in the end door, on its doorway and its steps
const DOOR_LAMP = {
  kind: 'lightSprites',
  plane: 'front',
  lights: [
    { name: 'lamp-halo', x: 352, y: 92, alpha: 0.9, flicker: 0.14 },
    { name: 'candle-halo', x: 352, y: 106, alpha: 0.9, flicker: 0.2 },
    { name: 'lamp-pool', x: 338, y: 146, alpha: 0.7, flicker: 0.14 },
  ],
};

export const TERRACE_AFTER = [
  {
    kind: 'lightSprites',
    plane: 'back',
    lights: [{ name: 'calm-wash', x: 192, y: 0, alpha: 0.4, flicker: 0.03 }],
  },
  DOVES,
  DOOR_LAMP,
  {
    kind: 'leaves',
    color: 'petals',
    plane: 'front',
    count: 22,
    drift: 1,
    wind: 0.16,
    fleck: true,
  },
  // before the flowers, below the dark doorway, where two pale wings would look out like eyes
  { ...BUTTERFLIES, plane: 'front', count: 4, top: 158, bottom: 186, drift: 0.8 },
];
