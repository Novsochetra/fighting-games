const GROUND = 184;

const frames = (name, count = 4) => Array.from({ length: count }, (_, i) => `${name}-${i}`);

// a flame at `x`, `rise` over the road, the deck its light lies on `floor` over it: what the deck
// keeps of it, and the streak it lays on the water under it, wherever the flood has come to. A lamp
// out in the open (`wash`) also warms the posts, jars and cloth that stand round it
const lamp = (x, rise, floor, wash = false) => ({ x, rise, floor, wash });

const LAMPS = [
  lamp(37, 46, 16, true),
  lamp(73, 38, 32),
  lamp(172, 88, 64),
  lamp(209, 83, 64),
  lamp(250, 29, null, true),
  lamp(443, 74, 48),
  lamp(574, 19, null),
  lamp(667, 61, 32, true),
  lamp(789, 80, 64, true),
  lamp(794, 29, null, true),
  // its deck ends at the bridge's stump, and its light on the boards with it
  { ...lamp(1134, 81, 32, true), onBoards: { name: 'pool-lamp', x: 1103 } },
  lamp(1169, 72, 48),
];

// those that hang out in the rain, which is lit as it falls past them
const IN_RAIN = [37, 667, 789, 1134, 1169];

const HALF = { lamp: 23, torch: 32 };

// a small bright halo in a wide faint one, each lamp's on a beat of its own
const halos = ({ x, rise }, i) =>
  [
    ['halo-lamp', HALF.lamp, 0.36],
    ['halo-torch', HALF.torch, 0.4],
  ].map(([name, half, alpha]) => ({
    name,
    x,
    y: GROUND - rise - half,
    alpha,
    flicker: 0.1 + (i % 3) * 0.05,
  }));

// the pool lies over the deck's walk line, so its planks' top edges take the light
const pool = ({ x, floor, onBoards }) => ({
  name: 'pool-torch',
  x,
  y: GROUND - floor - 6,
  alpha: 0.8,
  flicker: 0.12,
  ...onBoards,
});

const wash = ({ x, rise }) => ({
  name: 'halo-fire',
  x,
  y: GROUND - rise - 46,
  alpha: 0.24,
  flicker: 0.08,
});

// the rooms' own light, spilt on the boards before their doors
const ROOMS = [
  { name: 'halo-fire', x: 487, y: 78, alpha: 0.32, flicker: 0.18 },
  { name: 'pool-fire', x: 490, y: 127, alpha: 0.62, flicker: 0.18 },
  // and what falls through between the boards under the hearth
  { name: 'halo-torch', x: 489, y: 132, alpha: 0.24, flicker: 0.18 },
  { name: 'pool-lamp', x: 408, y: 131, alpha: 0.55, flicker: 0.1 },
  { name: 'halo-torch', x: 976, y: 58, alpha: 0.42, flicker: 0.14 },
  { name: 'pool-torch', x: 976, y: 97, alpha: 0.6, flicker: 0.14 },
  { name: 'halo-lamp', x: 940, y: 52, alpha: 0.4, flicker: 0.1 },
  { name: 'halo-lamp', x: 996, y: 72, alpha: 0.4, flicker: 0.2 },
];

const streak = (x, i, name = 'reflect-lamp', alpha = 0.7) => ({
  frames: frames(name),
  x,
  y: 1,
  onWater: true,
  period: 9,
  phase: i * 13,
  blend: 'lighter',
  alpha,
});

const LIT_RAIN = frames('dress/village/lamp-rain');

const litRain = ({ x, rise }, i) => ({
  frames: LIT_RAIN,
  x,
  y: GROUND - rise - 24,
  period: 3,
  phase: i * 5,
  blend: 'lighter',
  alpha: 0.8,
});

export const VILLAGE_LAMPS_FX = LIT_RAIN;

export const VILLAGE_LAMPS = [
  {
    kind: 'lightSprites',
    plane: 'road',
    lights: [
      ...LAMPS.flatMap(halos),
      ...LAMPS.filter(({ floor }) => floor !== null).map(pool),
      ...LAMPS.filter((light) => light.wash).map(wash),
      ...ROOMS,
    ],
  },
  {
    kind: 'loops',
    plane: 'front',
    loops: [
      ...LAMPS.filter(({ x }) => IN_RAIN.includes(x)).map(litRain),
      ...LAMPS.map(({ x }, i) => streak(x, i)),
      streak(487, 2, 'reflect-torch'),
      streak(408, 4),
      streak(976, 6, 'reflect-torch'),
      streak(940, 3),
    ],
  },
];
