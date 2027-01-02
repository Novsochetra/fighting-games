import { halfWay, sceneOf, waterGlints } from './tonle-sap-scene-make.js';

const LEFT = -8;
const { standing, afloat, water } = sceneOf(LEFT);

// where a lantern burns in its picture, [x, y]; on the string every other one, or their halos run
// together into a wash of light
const LAMPS = {
  lights: [
    [14, 18],
    [54, 24],
    [94, 18],
  ],
};
const POLE_LAMP = { lights: [[26, 17]] };
const BARGE_LAMPS = {
  lights: [
    [35, 42],
    [94, 41],
    [146, 44],
    [231, 41],
    [270, 39],
    [305, 40],
  ],
};

const AFLOAT = [
  [
    ['raft-long', -8, 175],
    ['lantern-pole', 213, 95, POLE_LAMP],
    ['lamps', 117, 98, LAMPS],
    ['stall', 10, 95],
    ['crates', 142, 127],
    ['mangoes', 36, 147],
    ['crabs', 70, 148],
  ],
  [
    ['raft-high', 249, 121],
    ['cat-sits', 267, 100],
    ['hats', 307, 101],
  ],
  [['barge', 362, 18, BARGE_LAMPS]],
  [['noodle-boat', 708, 145]],
  [
    ['raft-long-turned', 866, 175],
    ['plate', 896, 69],
    ['market-dog', 874, 155],
    ['hens', 1052, 150],
  ],
];

const PLANTS = [
  ['plants', 232, 193],
  ['plants-turned', 790, 193],
];

export const MARKET_SCENE = {
  plate: { name: 'ts-market-far', parallax: 0.027, shiftX: -10 },
  layers: [
    ...halfWay('ts-market-middle', { width: 600, top: 118, shiftX: -2 }),
    ...water('market-water-back', { width: 1104, top: 168, sides: [-1, 1], period: 260 }),
    ...afloat(AFLOAT),
  ],
  fronts: [
    ...water('market-water-front', { width: 1104, top: 198, sides: [-1, 1], period: 210 }),
    ...standing(PLANTS),
  ],
  ambient: waterGlints(LEFT, {
    spans: [
      [0, 228],
      [318, 786],
      [876, 1180],
    ],
    color: 'coralGlints',
  }),
};
