// every picture of light and water a zone's air may play, so any of them can be named without
// listing it; the flood loads its own sheets. The `air-` pictures are np_air.py's,
// but the splash, which is np_water_small.py's
const playing = (count, ...names) =>
  names.flatMap((name) => Array.from({ length: count }, (_, frame) => `${name}-${frame}`));

const LIGHT = [
  'air-shaft-green',
  'air-shaft-green-thin',
  'air-mote',
  ...playing(2, 'air-haze'),
  ...playing(3, 'air-twinkle-s', 'air-twinkle-m', 'air-twinkle-l'),
  ...playing(4, 'air-shine'),
  ...playing(4, 'air-star', 'air-star-gold'),
  ...playing(8, 'air-smoke', 'air-dapple-a', 'air-dapple-b', 'air-caustwall', 'air-caustarch'),
];

const WATER = [...playing(4, 'air-ring'), ...playing(5, 'air-splash')];

const LIFE = [
  ...playing(4, 'air-carp', 'air-carp-small', 'air-fry'),
  ...playing(4, 'fry-barb'),
  ...playing(8, 'air-egret-mid', 'air-egret-far'),
  ...playing(4, 'air-egret-mid-stand', 'air-egret-far-stand'),
  ...['glide', 'bank', 'land-0', 'land-1'].flatMap((pose) => [
    `air-egret-mid-${pose}`,
    `air-egret-far-${pose}`,
  ]),
  ...['up', 'level', 'down'].map((pose) => `air-leap-${pose}`),
  ...playing(3, 'air-petal'),
  ...playing(6, 'air-turn-fig', 'air-turn-dry'),
  ...playing(3, 'air-butterfly-gold', 'air-butterfly-white', 'air-dragonfly-blue'),
  'air-petal-lying',
];

export const NEAK_PEAN_FX = [
  ...playing(4, 'glints', 'glints-pale', 'np-torchlight'),
  ...playing(3, 'np-lamplight'),
  ...LIGHT,
  ...WATER,
  ...LIFE,
];
