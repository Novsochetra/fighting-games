import { CURRENT, DRIFT_BODIES, DRIFT_FX, DRIFT_WAKES } from './phnom-da-air-court-drift.js';
import { FLOOD_FX, FLOOD_WATER } from './phnom-da-air-court-flood.js';

const MIDDLE = 192;

export const playing = (name, count = 4) =>
  Array.from({ length: count }, (_, frame) => `${name}-${frame}`);

const mirror = (name, look) => ({
  frames: playing(name),
  x: MIDDLE,
  y: 1,
  onWater: true,
  period: 18,
  ...look,
});

// the gold of the far water, right down to the flood's own line
const FAR_MIRROR = {
  kind: 'loops',
  plane: 'back',
  loops: [mirror('court-mirror-far', { y: -12 })],
};

// the sky, the tower and the guardians turned over in the still water: all of them once it stands
// over the causeway, and only the sky while the causeway's own reflection lies between
const MIRROR = {
  kind: 'loops',
  plane: 'front',
  loops: [
    mirror('court-mirror-low', { shows: [164, 182] }),
    mirror('court-mirror-high', { shows: [172, 156] }),
  ],
};

// and the same light on the water nearest the viewer, which lies over all the rest
const NEAR_MIRROR = {
  kind: 'loops',
  plane: 'over',
  loops: [mirror('court-mirror-near', { y: 38, shows: [172, 156] })],
};

// what lies on the water before the causeway, [middle, picture, its rows]: lotus comes up to the
// hero's ankles as the water rises
const AFLOAT = [
  [22, 'dress/court-lotus-a', 13],
  [138, 'dress/court-lotus-c', 6],
  [298, 'dress/court-lotus-d', 11],
];

const FLOTSAM = {
  kind: 'loops',
  plane: 'front',
  loops: AFLOAT.map(([x, picture, tall]) => ({
    frames: [picture],
    x,
    y: 2 - tall,
    onWater: true,
  })),
};

// the drain in the causeway's head
const RUN_OFF = {
  kind: 'loops',
  plane: 'road',
  loops: [
    {
      frames: ['runoff-mid-8-0'],
      x: 116,
      y: 178,
      fall: {
        to: 216,
        speed: 2.4,
        lip: { frames: ['lip-8'], sink: 3 },
        foam: { frames: playing('froth-20'), period: 6, sink: 1 },
      },
    },
  ],
};

// a duck and a drake potter about before an arch each, and as the water climbs they are lifted a
// little on the nearer of it, clear of the fighters' feet
const DUCKS = {
  kind: 'swimmers',
  plane: 'front',
  swimmers: [
    ['dress/court-duck', 158, 182, 0.09, 260],
    ['dress/court-drake', 222, 262, 0.12, 380],
  ].map(([bird, from, to, speed, rest], i) => ({
    frames: playing(bird),
    flies: playing(`${bird}-fly`, 2),
    period: 12 + i * 2,
    from,
    to,
    speed,
    rest,
    paces: true,
    sink: 1,
    bob: 1,
    wake: 14,
    rides: [192, 0.3],
  })),
};

// the bright openings of the two arches on the water before them
const SHINE = {
  kind: 'loops',
  plane: 'front',
  loops: [169, 239].map((x, i) => ({
    frames: playing('court-arch-shine'),
    x,
    y: 2,
    onWater: true,
    shows: [178, 190],
    period: 13,
    phase: i * 7,
    alpha: 0.85,
  })),
};

export const COURT_WATER = [
  FAR_MIRROR,
  RUN_OFF,
  DRIFT_BODIES,
  MIRROR,
  NEAR_MIRROR,
  SHINE,
  ...CURRENT,
  ...FLOOD_WATER,
  DRIFT_WAKES,
  FLOTSAM,
  DUCKS,
];

export const COURT_WATER_FX = [
  ...['mirror-far', 'mirror-low', 'mirror-high', 'mirror-near', 'glints', 'arch-shine'].flatMap(
    (name) => playing(`court-${name}`),
  ),
  ...['dress/court-duck', 'dress/court-drake'].flatMap((name) => [
    ...playing(name),
    ...playing(`${name}-fly`, 2),
  ]),
  ...AFLOAT.map(([, picture]) => picture),
  ...DRIFT_FX,
  ...FLOOD_FX,
];
