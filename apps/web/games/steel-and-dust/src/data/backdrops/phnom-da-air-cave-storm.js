const frames = (name, count) => Array.from({ length: count }, (_, frame) => `${name}-${frame}`);

// the storm over the great chamber's hole: it rains in past the clouds, mist turns over at the spout
const DOWNPOUR = {
  kind: 'loops',
  plane: 'road',
  loops: [
    { frames: frames('cave-curl', 8), x: 904, y: 0, period: 11 },
    { frames: frames('cave-rain', 6), x: 904, y: 0, period: 2 },
  ],
};

// and bursts on the root bridge across it: where, by the row of its stones there
const SPOTS = [
  [879, 39],
  [889, 46],
  [901, 50],
  [913, 49],
  [923, 53],
  [932, 51],
];
const BURSTS = {
  kind: 'loops',
  plane: 'road',
  loops: SPOTS.map(([x, row], i) => ({
    frames: [...frames('cave-burst', 4), ...Array(5 + ((i * 3) % 7)).fill('dress/cave-skybat-0')],
    x,
    y: row - 3,
    period: 3,
    phase: i * 11,
  })),
};

export const CAVE_STORM_FX = [
  ...frames('cave-curl', 8),
  ...frames('cave-rain', 6),
  ...frames('cave-burst', 4),
];

export const CAVE_STORM = [DOWNPOUR, BURSTS];
