import { gridOf } from '../missions/specs/21-phnom-da-grid.js';

const { at } = gridOf(4);

const halo = (name, half) => (x, y, alpha) => ({ name, x, y: y - half, alpha, flicker: 0.2 });
const lampAt = halo('halo-lamp', 23);
const candleAt = halo('halo-candle', 13);
const torchAt = halo('halo-torch', 32);
const fireAt = halo('halo-fire', 46);
const poolAt = (name, half) => (x, row, alpha) => ({
  name,
  x,
  y: row - half,
  alpha,
  flicker: 0.16,
});

// the day: through the hole he fell by, the crack over the sump and the great chamber's hole
const DAYLIGHT = {
  kind: 'lightSprites',
  plane: 'road',
  lights: [
    { name: 'cave-beam-low', x: 77, y: 6, alpha: 0.95, flicker: 0.05 },
    // off the crack over the sump, onto the arch's end and the left side of its great column
    { name: 'cave-ray', x: 287, y: 6, alpha: 0.75, flicker: 0.08 },
    // what of it finds the crack in the arch, down to the still pool under it
    { name: 'cave-beam-pool', x: 343, y: 119, alpha: 0.9, flicker: 0.06 },
    { name: 'cave-beam', x: 952, y: 52, alpha: 0.8, flicker: 0.05 },
    // a column of cold light down the hoist's shaft, round its rope and behind who fights there
    { name: 'cave-rope-ray', x: 1048, y: -16, alpha: 0.9, flicker: 0.04 },
  ],
};

const FIRES = {
  kind: 'lightSprites',
  plane: 'road',
  lights: [
    fireAt(192, 142, 0.55),
    poolAt('pool-fire', 9)(192, 153, 0.75),
    candleAt(483, 95, 0.6),
    poolAt('pool-fire', 9)(483, 138, 0.4),
    candleAt(461, 124, 0.8),
    candleAt(493, 124, 0.8),
    lampAt(at(36) + 8, 109, 0.35),
    poolAt('pool-torch', 7)(at(36) + 10, 153, 0.7),
    torchAt(at(49) - 2, 100, 0.75),
    poolAt('pool-torch', 7)(at(49) - 6, 121, 0.55),
    torchAt(1118, 100, 0.8),
    poolAt('pool-torch', 7)(1112, 121, 0.6),
  ],
};

// what each flame throws on the rock round it, the cell's light out over its doorstep, and the day
// where it lands on a floor
const warmAt = (x, row, alpha) => ({ name: 'cave-warm', x, y: row - 48, alpha, flicker: 0.12 });
const wideAt = (x, row, alpha) => ({
  name: 'cave-warm-wide',
  x,
  y: row - 78,
  alpha,
  flicker: 0.1,
});
const coolAt = (x, row, alpha) => ({ name: 'cave-cool', x, y: row - 10, alpha, flicker: 0.04 });

const POOLS = {
  kind: 'lightSprites',
  plane: 'road',
  lights: [
    wideAt(194, 124, 0.8),
    warmAt(186, 136, 0.6),
    wideAt(483, 112, 0.4),
    { name: 'cave-spill', x: 482, y: 126, alpha: 0.9, flicker: 0.14 },
    warmAt(588, 111, 0.8),
    wideAt(786, 100, 0.55),
    warmAt(806, 168, 0.4),
    warmAt(1081, 82, 0.5),
    wideAt(1106, 102, 0.55),
    { name: 'cave-heap-lit', x: 62, y: 98, alpha: 0.95, flicker: 0.05 },
    coolAt(78, 138, 0.9),
    { name: 'cave-pool-day', x: 353, y: 178, alpha: 0.9, flicker: 0.08 },
    coolAt(308, 121, 0.6),
    coolAt(940, 136, 0.5),
    coolAt(1044, 120, 0.4),
  ],
};

// the hoist's lantern on its post, its rail and the end of its deck
const ON_THINGS = {
  kind: 'lightSprites',
  plane: 'front',
  lights: [warmAt(1078, 96, 0.35)],
};

export const CAVE_LIGHT_FX = [
  ...['cave-beam-low', 'cave-ray', 'cave-beam', 'cave-rope-ray', 'cave-spill', 'cave-warm'],
  'cave-warm-wide',
  'cave-cool',
  ...['cave-beam-pool', 'cave-pool-day', 'cave-heap-lit'],
];

export const CAVE_LIGHTS = [DAYLIGHT, POOLS, FIRES, ON_THINGS];
