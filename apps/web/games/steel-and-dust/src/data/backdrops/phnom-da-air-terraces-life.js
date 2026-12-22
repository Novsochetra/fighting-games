const four = (name) => [0, 1, 2, 3].map((frame) => `${name}-${frame}`);

const DUCKS = {
  frames: four('terraces/duck'),
  period: 12,
  from: 620,
  to: 290,
  speed: 0.16,
  rest: 240,
  paces: true,
  sink: 2,
  bob: 1,
  bobPeriod: 90,
  wake: 26,
  faces: 'left',
};

const reeds = (name, x, y, period) => ({
  frames: four(`terraces/reeds-${name}`),
  x,
  y,
  onWater: true,
  period,
  phase: x,
});

// reeds in the flood by the tunnel's ledge, round the divers' breathing reeds; they ride the water
const REED_BED = {
  kind: 'loops',
  plane: 'front',
  loops: [reeds('tall', 445, -24, 17), reeds('low', 519, -12, 13), reeds('bent', 545, -15, 15)],
};

// flowers let go by the old tree at the kerb and by the young one on its block: they turn as they fall
const flowersFrom = (x, y, to) => ({
  frames: four('terraces/flowers'),
  x,
  y,
  period: 15,
  phase: x,
  fall: { to, speed: 0.45 },
});

const FLOWERS = {
  kind: 'loops',
  plane: 'road',
  loops: [flowersFrom(336, 34, 119), flowersFrom(398, 62, 103), flowersFrom(444, 84, 119)],
};

// the raiders' boat, made fast under the corbel vault with a bowl of oil alight in it
const MOORED = {
  kind: 'loops',
  plane: 'road',
  loops: [
    { frames: four('terraces/moored'), x: 792, y: -24, onWater: true, period: 15 },
    {
      frames: ['halo-candle'],
      x: 790,
      y: -34,
      onWater: true,
      blend: 'lighter',
      alpha: 0.75,
    },
  ],
};

export const TERRACES_LIFE = [
  FLOWERS,
  MOORED,
  REED_BED,
  { kind: 'swimmers', plane: 'road', part: 'body', swimmers: [DUCKS] },
  { kind: 'swimmers', plane: 'front', part: 'wake', swimmers: [DUCKS] },
];

export const TERRACES_LIFE_FX = [
  'reeds-tall',
  'reeds-low',
  'reeds-bent',
  'flowers',
  'duck',
  'moored',
].flatMap((name) => four(`terraces/${name}`));
