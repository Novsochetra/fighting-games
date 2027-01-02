import { designOf, riseOf } from './13-tonle-sap-design.js';

// its picture begins where the forest's ends, a little before its left wall
const ROAD = 96;
const LENGTH = 960;
const { at, floors, hollows, gaps, highWays, standing } = designOf(-ROAD);

const placed = (pieces) => pieces.map(([x, ...rest]) => [at(x), ...rest]);

const GROUND = [
  // the bank, the long plates under the pod, and the dead engine's own floor
  [80, 176],
  [192, 184],
  [384, 176],
  [864, 160],
];

const LEDGES = [
  // up the broken ribs to the pod's ledge
  [88, 32, 158],
  [125, 28, 144],
  [153, 37, 121],
  [192, 128, 104],
  // over the round machine and the pipe up to the engine's left shoulder
  [442, 24, 150],
  [466, 28, 158],
  [428, 78, 112],
  [413, 98, 60],
  // over the vent to its right one
  [646, 34, 154],
  [607, 103, 104],
  // and the plate on its two ropes
  [754, 69, 149],
];

const ABOVE_THE_SCREEN = 216;

// the ship's own roof, and the ledge the pod came to rest on: [from, to, top, bottom]
const roof = (from, to, row) => [at(from), at(to), ABOVE_THE_SCREEN, riseOf(row), { solid: true }];
const BLOCKS = [
  roof(144, 208, 16),
  roof(208, 384, 32),
  roof(704, 784, 24),
  roof(784, 864, 16),
  roof(864, LENGTH, 40),
  // what goes on in the next zone, so this one is laid with no open end at it
  [at(LENGTH), at(LENGTH + 16), ABOVE_THE_SCREEN, riseOf(24)],
  [at(192), at(320), riseOf(104), riseOf(120)],
];

const DRESS = [
  [55, 'ts-wreck-ring'],
  [13.5, 'ts-wreck-mushrooms'],
  [141.5, 'ts-wreck-rib-steps-turned'],
  [173.5, 'ts-wreck-root', 111],
  [257, 'ts-wreck-pod', 80],
  [342, 'ts-wreck-cables-long', 113],
  [241.5, 'ts-wreck-bat-1', 137],
  [252.5, 'ts-wreck-bat-2', 138],
  [278, 'ts-wreck-machine'],
  [345.5, 'ts-wreck-crab'],
  [903.5, 'ts-wreck-rib-stump'],
  [913, 'ts-wreck-cables-short', 93],
];

export const THE_WRECK = {
  label: 'The Wreck',
  scene: 'wreck',
  road: ROAD,
  sceneFrom: -ROAD,
  screens: 2.25,
  tiles: 'ts-hull',
  // the next zone's colours begin where one plate ends, not through the middle of it
  materials: [[at(LENGTH - 16), at(LENGTH + 16), 'ts-hull-pool']],
  ground: floors({ from: -ROAD, to: at(LENGTH), row: 160 }, GROUND),
  hollows: hollows([[384, 736, 176]]),
  blocks: BLOCKS,
  moats: gaps([[732, 800]]),
  platforms: highWays(LEDGES),
  crateAt: at(560),
  crateKind: 'shipBox',
  breakables: [
    [at(214), 'shipCanister'],
    [at(845), 'shipCase'],
  ],
  waves: [
    {
      kinds: ['assassin', 'knife', 'jackal', 'scrapper'],
      at: at(206),
      standing: [standing('sling', 290, 104)],
    },
    {
      kinds: ['shield', 'assassin', 'knife'],
      at: at(400),
      standing: [standing('bomber', 470, 60), standing('sling', 660, 104)],
    },
    {
      kinds: ['jackal', 'scrapper', 'shield', 'knife'],
      at: at(560),
      standing: [standing('assassin', 690, 104)],
    },
    {
      kinds: ['shield', 'assassin', 'scrapper', 'jackal'],
      at: at(880),
      standing: [standing('bomber', 640, 104), standing('knife', 790, 149)],
    },
  ],
  dress: placed(DRESS),
};
