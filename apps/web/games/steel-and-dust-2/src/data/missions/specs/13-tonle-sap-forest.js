import { designOf } from './13-tonle-sap-design.js';

const { at, floors, hollows, gaps, highWays, highSteps, boards, standing } = designOf(-192);

const placed = (pieces) => pieces.map(([x, ...rest]) => [at(x), ...rest]);

const GROUND = [
  // the root between the first banks
  [120, 168],
  [138, 160],
  [187, 168],
  [202, 152],
  [272, 168],
  // the giant tree's floor, and the bank behind it
  [320, 176],
  [704, 168],
  [752, 160],
  // the rope bridge, and the bank the old hull lies on
  [794, 192],
  [980, 168],
  [1040, 152],
];

const PAINTED = [
  [112, 144, 168],
  [144, 192, 160],
  [192, 208, 168],
  [336, 704, 176],
  [784, 992, 192],
];

// over the root, on the giant tree's floor and across the rope bridge
const BOARDS = [
  [138, 49, 158],
  [187, 15, 166],
  [320, 384, 171],
  [804, 26, 187],
  [830, 16, 189],
  [846, 58, 191],
  [904, 16, 190],
  [920, 16, 188],
  [936, 30, 185],
];

const LIMBS = [
  // the giant tree's broken end, its lower limb and its bough
  [308, 26, 112],
  [326, 378, 103],
  [308, 154, 64],
];

// over the back of the hull that fell from the stars
const HULL = [
  [1050, 14, 134],
  [1064, 11, 124],
  [1075, 17, 112],
  [1092, 50, 106],
  [1142, 30, 99],
  [1172, 22, 93],
  [1194, 48, 101],
];

const DRESS = [
  // these two stand before the banks at their sides, their roots down in the water
  [160.5, 'ts-forest-knee', -48],
  [519, 'ts-forest-tree', -84],
  [60.5, 'ts-fern'],
  [1143.5, 'ts-hull'],
  [243.5, 'ts-mushrooms'],
  [760.5, 'ts-fern-turned', -8],
  // the near half of what grows over the edge of the wreck's own bank
  [1261.5, 'ts-wreck-mushrooms'],
];

export const DROWNED_FOREST = {
  label: 'Drowned Forest',
  scene: 'forest',
  screens: 2.75,
  tiles: 'ts-forest',
  ground: floors({ from: -150, to: at(1248), row: 160 }, GROUND),
  hollows: hollows(PAINTED),
  moats: gaps([
    [112, 128],
    [194, 208],
    [784, 804],
    [966, 992],
  ]),
  platforms: [...boards(BOARDS), ...highWays(LIMBS), ...highSteps(HULL)],
  crateAt: at(660),
  crateKind: 'forestChest',
  breakables: [
    [at(90), 'forestBasket'],
    [at(470), 'forestJar'],
    [at(1016), 'forestCrate'],
  ],
  waves: [
    {
      kinds: ['knife', 'jackal', 'scrapper'],
      at: at(236),
      standing: [standing('sling', 360, 103)],
    },
    {
      kinds: ['assassin', 'shield', 'knife'],
      at: at(420),
      standing: [standing('bomber', 420, 64), standing('sling', 560, 103)],
    },
    {
      kinds: ['jackal', 'scrapper', 'knife'],
      at: at(724),
      standing: [standing('shield', 1016, 168)],
    },
    {
      kinds: ['shield', 'assassin', 'scrapper', 'jackal'],
      at: at(1060),
      standing: [standing('sling', 1120, 106)],
    },
  ],
  dress: placed(DRESS),
};
