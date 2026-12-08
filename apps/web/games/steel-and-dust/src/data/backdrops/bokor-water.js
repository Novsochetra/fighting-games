export const ROAD_WATER = [
  {
    kind: 'steamPuffs',
    plane: 'front',
    emitters: [
      { x: 598, y: 200 },
      { x: 610, y: 200 },
    ],
    rise: 12,
    size: [8, 22],
    alpha: 0.6,
    life: 40,
  },
  {
    kind: 'steamPuffs',
    plane: 'back',
    emitters: [
      { x: 570, y: 206 },
      { x: 624, y: 206 },
    ],
    rise: 4,
    lean: 10,
    size: [30, 44],
    alpha: 0.25,
    life: 300,
  },
];

export const HEATH_STREAM = {
  kind: 'waterStrip',
  plane: 'front',
  from: 336,
  to: 416,
  surface: 190,
  depth: 14,
  shimmer: 376,
  drops: [352, 398],
};

export const ROAD_PUDDLES = {
  kind: 'puddleRings',
  plane: 'front',
  spots: [
    { x: -96, y: 179 },
    { x: 520, y: 195 },
  ],
};

export const CISTERN_WATER = {
  kind: 'waterStrip',
  plane: 'front',
  from: 240,
  to: 368,
  surface: 188,
  depth: 12,
  shimmer: 304,
  drops: [272, 336],
};

export const CELLAR_DRIPS = [
  { x: 120, y: 64, fall: 120 },
  { x: 200, y: 64, fall: 120 },
  { x: 272, y: 64, fall: 124 },
  { x: 336, y: 64, fall: 124 },
  { x: 400, y: 64, fall: 104 },
  { x: 560, y: 64, fall: 104 },
  { x: 622, y: 142, fall: 42 },
  { x: 659, y: 142, fall: 42 },
  { x: 685, y: 142, fall: 42 },
  { x: 900, y: 56, fall: 96 },
  { x: 1000, y: 56, fall: 128 },
];

export const CELLAR_STEAM = [
  {
    kind: 'steamWisps',
    plane: 'front',
    emitters: [
      { x: 424, y: 112 },
      { x: 470, y: 128 },
    ],
  },
];

export const ROOF_FOG_RISING = [
  {
    kind: 'steamPuffs',
    plane: 'front',
    emitters: [40, 100, 160, 220, 280, 340].map((x) => ({ x, y: 198 })),
    rise: 8,
    lean: -24,
    size: [40, 64],
    alpha: 0.5,
    life: 220,
  },
];
