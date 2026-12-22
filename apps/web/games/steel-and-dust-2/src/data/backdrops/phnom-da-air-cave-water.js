import { gridOf } from '../missions/specs/21-phnom-da-grid.js';

const { at } = gridOf(4);

const frames = (name, count) => Array.from({ length: count }, (_, frame) => `${name}-${frame}`);

// the water's light at play on the undersides and the wall over it, and the far wall's cold on its brown
const ripples = frames('cave-ripple', 6);
const onLobe = frames('cave-lobe', 6);
const WATER_LIGHT = {
  kind: 'loops',
  plane: 'road',
  loops: [
    { frames: ripples, x: 576, y: 112, period: 11, blend: 'lighter', alpha: 0.9 },
    { frames: onLobe, x: 650, y: 80, period: 13, blend: 'lighter' },
  ],
};

// the flood sucking at the stones the piers stand in, and the rings that run out from the clear fall
const LAPS = {
  kind: 'loops',
  plane: 'front',
  loops: [
    ...[272, 398, 474, 531, 626, 968, 1028].map((x, i) => ({
      frames: frames('cave-lap', 4),
      x,
      y: -4,
      onWater: true,
      period: 11,
      phase: i * 13,
      flip: i % 2 === 1,
    })),
    {
      frames: frames('cave-ring', 6),
      x: 884,
      y: 0,
      onWater: true,
      period: 9,
      blend: 'lighter',
    },
    // where the thread down the last wall's cleft runs out into it
    {
      frames: frames('cave-ring', 6),
      x: 1128,
      y: 0,
      onWater: true,
      period: 11,
      phase: 23,
      blend: 'lighter',
      alpha: 0.6,
    },
  ],
};

// a thin broken line of foam where the sump's low floor goes down into the lake
const SHORE = {
  kind: 'loops',
  plane: 'front',
  loops: [298, 366].map((x, i) => ({
    frames: frames('cave-wet', 4),
    x,
    y: -1,
    onWater: true,
    period: 10,
    phase: i * 17,
    blend: 'lighter',
    alpha: 0.75,
  })),
};

const LULLS = {
  kind: 'loops',
  plane: 'front',
  loops: [30, 128, 262, 356, 430, 560, 660, 752, 852, 962, 1050, 1140].map((x, i) => ({
    frames: frames('cave-lull', 4),
    x,
    y: 2 + (i % 3) * 3,
    onWater: true,
    period: 13,
    phase: i * 9,
    blend: 'lighter',
    alpha: 0.45,
  })),
};

// every light lies broken on the flood under it, in its own colour, wherever the water stands
const lying = (name, x, alpha) => ({
  frames: frames(name, 4),
  x,
  y: 1,
  onWater: true,
  period: 9,
  phase: x % 31,
  blend: 'lighter',
  alpha,
});

const ON_WATER = {
  kind: 'loops',
  plane: 'front',
  loops: [
    lying('cave-gleam-fire', 190, 0.8),
    lying('cave-gleam-day', 278, 0.9),
    lying('cave-gleam-day', 354, 0.8),
    lying('cave-gleam-candle', 478, 0.8),
    lying('cave-gleam-lamp', at(36) + 8, 0.6),
    lying('cave-gleam-lamp', 801, 1),
    lying('cave-patch', 906, 0.9),
    lying('cave-gleam-lamp', 1081, 0.9),
    lying('cave-gleam-candle', 1118, 0.8),
  ],
};

export const CAVE_WATER_FX = [
  ...ripples,
  ...onLobe,
  ...frames('cave-ring', 6),
  ...['fire', 'day', 'candle', 'lamp'].flatMap((name) => frames(`cave-gleam-${name}`, 4)),
  ...['cave-patch', 'cave-lull', 'cave-lap'].flatMap((name) => frames(name, 4)),
];

export const CAVE_WATER = [WATER_LIGHT, LAPS, SHORE, LULLS, ON_WATER];
