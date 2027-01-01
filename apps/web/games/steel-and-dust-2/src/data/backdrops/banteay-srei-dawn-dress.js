const still = (names, options = {}) =>
  Object.fromEntries(names.map((name) => [name, { file: `dress/${name}`, ...options }]));

const playing = (name, order, period, options = {}) => ({
  [name]: {
    file: `dress/${name}-0`,
    frames: order.map((i) => `dress/${name}-${i}`),
    period,
    ...options,
  },
});

const FINDS = ['lintel', 'jar', 'millstone', 'shells', 'pillars'].map(
  (name) => `road-find-${name}`,
);

// the Causeway's stand by their left edge
const BY_LEFT = { anchor: 'left' };
const POSTS = ['whole', 'leaning', 'headless', 'cracked', 'sunk', 'cloth'].map(
  (name) => `way-post-${name}`,
);
const WAY = {
  ...still(
    [
      ...['way-under-wall', 'way-piers', 'way-gate', 'way-wall-window', ...POSTS],
      ...['way-gallery-first', 'way-gallery-stump', 'way-gallery-long'],
      ...['way-bud-fallen', 'way-sledge', 'way-jar', 'way-heap', 'way-store'],
      ...['way-straw-high', 'way-straw-middle', 'way-straw-low'],
    ],
    BY_LEFT,
  ),
  ...still(['way-lamp'], { ...BY_LEFT, lit: [[7, 4]] }),
  ...still(['way-fire'], { ...BY_LEFT, lit: [[12, 21]] }),
};

const MOAT = still(
  [
    ...['wall', 'hut', 'tree', 'crane', 'wall-high', 'bridge-long', 'bridge-short'],
    ...['basket', 'trap', 'trap-lying', 'turtle', 'mooring', 'reeds-tall', 'reeds-low'],
    ...['lotus-wide', 'lotus-one', 'lotus-pod'],
  ].map((name) => `moat-${name}`),
  BY_LEFT,
);

const COURT = {
  ...still(
    [
      ...[
        'hoist-frame',
        'stage-high',
        'stage-long',
        'gate',
        'library',
        'hanging-stone',
        'props',
        'dug-heap',
      ],
      ...['keeper-monkey', 'keeper-eagle', 'keeper-lion', 'lintels', 'barricade', 'jar-red'],
      ...['dish', 'fallen', 'straw-high', 'straw-middle', 'straw-low', 'fern-small', 'blossoms'],
    ].map((name) => `court-${name}`),
    BY_LEFT,
  ),
  ...still(['court-camp'], { ...BY_LEFT, lit: [[40, 8]] }),
  ...still(['court-incense'], { ...BY_LEFT, lit: [[11, 9]] }),
};

const HALL = {
  ...still(
    [
      ...['bridge-long', 'bridge-short', 'machine', 'under', 'pump', 'heap', 'mushrooms'],
      'pillar-broken',
      ...['mushrooms-small', 'fern-small', 'leaves-wide', 'leaves-small'],
    ].map((name) => `hall-${name}`),
    BY_LEFT,
  ),
  ...playing('hall-mouth', [0, 1, 2, 3], 5, BY_LEFT),
  ...still(['hall-tripod'], { ...BY_LEFT, lit: [[20, 30]] }),
  ...still(['hall-candles'], { ...BY_LEFT, lit: [[6, 5]] }),
};

const PLATFORM = still(
  [
    ...['well', 'curb', 'curb-low', 'heap', 'mast', 'mast-low', 'crown', 'basin', 'dish'],
    ...['keeper-monkey', 'keeper-eagle', 'torn-slabs', 'cotton-a', 'cotton-b'],
    ...['straw-high', 'straw-middle', 'straw-low'],
  ].map((name) => `plat-${name}`),
  BY_LEFT,
);
const GANTRY = still(['plat-gantry'], { ...BY_LEFT, lit: [[38, 38]] });

// what stands along the road and in it; made by concepts/stages/banteay-srei-28/scripts/road_yard.py
// and road_works.py
export const BANTEAY_SREI_DAWN_DRESS = {
  ...still(['yard-house'], { sink: 1, behind: true, lit: [[76, 85]] }),
  ...still(['yard-jars', 'yard-basket'], { sink: 1 }),
  ...playing('yard-washing', [0, 0, 1, 2, 1, 3, 0, 3], 13, { sink: 1 }),
  ...playing('yard-stove', [0, 1, 2, 1, 3, 2], 7, { sink: 2, lit: [[13, 20]] }),
  ...still(['yard-lamp'], { lit: [[4, 13]] }),
  ...still(['yard-tuft-0', 'yard-tuft-2', 'yard-tuft-3'], { sink: 9 }),
  ...still(['road-lamp'], { lit: [[5, 14]] }),
  ...still(['road-drain', 'road-lotus', 'road-stand', 'road-boat'], { behind: true }),
  ...still(['road-cart', 'road-traps', 'road-tubes', 'road-pots', 'road-shelter'], { sink: 2 }),
  ...playing('road-oven', [0, 1, 2, 3, 1, 0, 2], 7, {
    sink: 2,
    lit: [
      [14, 17],
      [36, 17],
    ],
  }),
  ...still(['road-stack', 'road-stack-low'], { sink: 2 }),
  ...still(FINDS),
  'road-find-lamp': { file: 'dress/road-find-lamp', lit: [[20, 20]] },
  ...WAY,
  ...MOAT,
  ...COURT,
  ...HALL,
  ...PLATFORM,
  ...GANTRY,
};
