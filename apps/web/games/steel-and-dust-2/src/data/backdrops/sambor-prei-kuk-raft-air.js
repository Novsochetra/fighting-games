import { BUTTERFLIES, FLOCK } from './sambor-prei-kuk-wings.js';

// the air of the Old Moat's ride: x from the zone's left wall, y a screen row

// the lamp in the embankment's niche, at the ruins' depth
const NICHE_LAMP = {
  kind: 'lightSprites',
  plane: 'back',
  lights: [{ name: 'raft-torch-small', x: -11, y: 114, parallax: 0.7, alpha: 0.17, flicker: 0.16 }],
};

// the landing's torch by day, at about half a night's strength: warm on the wall behind it, on its post
// and planks, and broken amber on the water under it, two pictures that breathe in turn
const TORCH_AT = 79;
const TORCH_ON_WALL = {
  kind: 'lightSprites',
  plane: 'back',
  lights: [
    { name: 'raft-torch', x: TORCH_AT, y: 113, alpha: 0.46, flicker: 0.16 },
    { name: 'raft-torch-small', x: TORCH_AT, y: 128, alpha: 0.4, flicker: 0.2 },
  ],
};
const TORCH_ON_LANDING = {
  kind: 'lightSprites',
  plane: 'front',
  lights: [
    { name: 'raft-torch-small', x: TORCH_AT, y: 128, alpha: 0.3, flicker: 0.24 },
    { name: 'pool-torch', x: TORCH_AT - 14, y: 180, alpha: 0.5, flicker: 0.18 },
    { name: 'raft-amber-a', x: 97, y: 197, alpha: 0.85, pulse: 74 },
    { name: 'raft-amber-b', x: 98, y: 197, alpha: 0.85, pulse: 58 },
  ],
};

const FISH_RINGS = {
  kind: 'puddleRings',
  plane: 'back',
  spots: [180, 300, 410, 520, 600, 700, 820, 930].map((x, i) => ({ x, y: 188 + (i % 3) * 3 })),
};

// where the old crossing's stumps, the post and the snag stand in the water
const STANDING = [316, 382, 462, 566, 724, 786];

// the water rings round the foot of each stump, post and snag, and of the far bank, as the rafts' swell
// reaches it
const FOOT_RINGS = {
  kind: 'lightSprites',
  plane: 'front',
  lights: [...STANDING, 952].map((x, i) => ({
    name: i % 2 ? 'ring-1' : 'ring-2',
    x,
    y: 193,
    alpha: 0.8,
    pulse: 90 + i * 17,
  })),
};

const three = (name) => [0, 1, 2].map((frame) => `${name}-${frame}`);
const four = (name) => [...three(name), `${name}-3`];

// what the ferry moves: a wave off each bow, drops off the rope's blocks, a slap of foam on each stump, post and
// snag as a hull's end goes by. `at` counts columns into the boat's own picture
const FERRY_SPRAY = {
  bow: {
    frames: three('raft-bow'),
    period: 9,
    y: 186,
    alpha: 0.95,
    at: { spRaft: 122, spBrickRaft: 121 },
  },
  drops: {
    frames: four('raft-drops'),
    period: 7,
    y: 170,
    at: { spRaft: [13, 114], spBrickRaft: [19, 113] },
  },
  slaps: { frames: three('raft-slap'), period: 9, y: 185, half: 20, reach: 24, at: STANDING },
};

// the ferry in the near swell: its bamboo and its load in broken dashes, foam behind the last raft
const FERRY_IN_WATER = {
  kind: 'boatMirrors',
  plane: 'front',
  y: 201,
  alpha: 0.8,
  period: 11,
  mirrors: { spRaft: four('raft-mirror-log'), spBrickRaft: four('raft-mirror-brick') },
  wake: { frames: four('raft-wake'), period: 9, y: 196, under: 12, alpha: 0.95 },
  spray: FERRY_SPRAY,
};

export const RAFT_AIR = [
  NICHE_LAMP,
  TORCH_ON_WALL,
  FISH_RINGS,
  FERRY_IN_WATER,
  FOOT_RINGS,
  TORCH_ON_LANDING,
  { ...FLOCK, period: 1300, y: 50 },
  { kind: 'glints', plane: 'back', count: 30, top: 148, bottom: 188, drift: 0.6 },
  { kind: 'glints', plane: 'front', count: 14, top: 192, bottom: 214, drift: 1 },
  { ...BUTTERFLIES, count: 3, top: 130, bottom: 178, drift: 0.8 },
  { kind: 'motes', plane: 'back', count: 8, drift: 0.4, top: 60, bottom: 170 },
  { kind: 'leaves', plane: 'front', count: 3, drift: 1.1, wind: 0.2, fleck: true },
];
