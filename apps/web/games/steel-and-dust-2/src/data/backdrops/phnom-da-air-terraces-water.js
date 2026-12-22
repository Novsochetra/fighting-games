const playing = (count, name) => Array.from({ length: count }, (_, frame) => `${name}-${frame}`);
const four = (name) => playing(4, name);

const FOAM = playing(6, 'terraces/fall-splash');

// a picture that ends where the flood has risen to: it stands still, and the water cuts it off
const standing = { speed: 0 };

// thin water off a drain's sill at row `y`: its strands run down inside the picture, which is as long as
// the fall at the flood's lowest
const thin = (name, x, y) => ({
  frames: playing(6, `terraces/fall-${name}`),
  x,
  y,
  period: 4,
  fall: { ...standing, foam: { frames: FOAM, period: 5, sink: 2 } },
});

const GATE_DRAIN = {
  frames: ['runoff-mid-16-0'],
  alpha: 0.92,
  x: 926,
  y: 153,
  phase: 2778,
  fall: {
    speed: 2.4,
    lip: { frames: ['lip-16'], sink: 3 },
    foam: { frames: four('froth-30'), period: 6, sink: 1 },
  },
};

export const FALLS = [
  thin('breach', 279, 120),
  thin('court', 649, 166),
  GATE_DRAIN,
  thin('last', 1120, 168),
];

// the flood's light sliding over the inside of the vaults: `y` is each one's crown
const soffit = (name, x, y) => ({
  frames: four(`terraces/soffit-${name}`),
  x,
  y,
  period: 13,
  phase: x,
  blend: 'lighter',
});

// the ride leaves its own shaft's wall under the deck, over the terrace's, so the first vault goes over
// that one in its turn
export const UNDER_THE_HOIST = [
  { frames: ['terraces/hoist-wall'], x: 72, y: 162, fall: standing },
  soffit('hoist', 88, 172),
  thin('hoist', 14, 172),
];

// the rain running down a stair, tread to tread: each flight a picture of its own, its middle and top
// row in the zone
const flight = (name, x, y) => ({ frames: four(`terraces/trickle-${name}`), x, y, period: 8 });

export const STAIRS = [flight('lower', 178, 132), flight('court', 760, 100)];

// ticks to a frame of a flame's own light
const FLICKER = 7;

// the raiders' oil bowl on the vault it hangs in, and in step with it on the water under it
const LAMPLIGHT = {
  frames: four('terraces/lamplight'),
  x: 306,
  y: 136,
  period: FLICKER,
  blend: 'lighter',
};

export const WATER_LIGHT = {
  kind: 'loops',
  plane: 'road',
  loops: [
    LAMPLIGHT,
    soffit('culvert', 218, 164),
    soffit('high', 306, 143),
    soffit('high', 384, 143),
    soffit('low', 618, 162),
    soffit('low', 694, 162),
    soffit('upper', 870, 144),
  ],
};

const lampOnWater = (x) => ({
  frames: four('reflect-lamp'),
  x,
  y: 1,
  onWater: true,
  phase: x,
  period: 9,
  blend: 'lighter',
  alpha: 0.7,
});

// the rain the settled court holds before the blind door, over the feet of who wades through it
const POOL = { frames: playing(8, 'terraces/court-pool'), x: 656, y: 134, period: 9 };

// what the sun has found, broken on the water under it: `x` is each one's middle
const gilt = (name, x, period = 14) => ({
  frames: four(`terraces/gilt-${name}`),
  x,
  y: 1,
  onWater: true,
  period,
  blend: 'lighter',
});

const GILT = [gilt('lantern', 306, FLICKER), gilt('door', 656), gilt('gate', 976)];

const AFLOAT = [
  { frames: four('terraces/lotus'), x: 392, y: -29, onWater: true, period: 24 },
  { frames: four('terraces/coconuts'), x: 1056, y: -8, onWater: true, period: 17 },
];

export const ON_THE_WATER = {
  kind: 'loops',
  plane: 'front',
  loops: [...GILT, ...[306, 458, 626, 686, 790].map(lampOnWater), POOL, ...AFLOAT],
};

export const TERRACES_WATER_FX = [
  ...['breach', 'court', 'last', 'hoist', 'splash'].flatMap((name) =>
    playing(6, `terraces/fall-${name}`),
  ),
  ...['culvert', 'high', 'low', 'upper', 'hoist'].flatMap((name) =>
    four(`terraces/soffit-${name}`),
  ),
  ...['lower', 'court'].flatMap((name) => four(`terraces/trickle-${name}`)),
  ...playing(8, 'terraces/court-pool'),
  ...['gate', 'door', 'lantern'].flatMap((name) => four(`terraces/gilt-${name}`)),
  ...four('terraces/lamplight'),
  ...four('terraces/lotus'),
  ...four('terraces/coconuts'),
  'terraces/hoist-wall',
];
