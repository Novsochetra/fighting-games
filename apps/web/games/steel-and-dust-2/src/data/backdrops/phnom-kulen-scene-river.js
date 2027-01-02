import { FALL_BEHIND, RIVER_AIR } from './phnom-kulen-air-river.js';
import { ROCK_ORDER, kulenScene } from './phnom-kulen-scene-make.js';

const LEFT = -296;
const MOUTH = LEFT + 1152 + 20;
const { standing, halfWay, far } = kulenScene({ left: LEFT, art: 'river' });

const HALF_WAY = [
  ['air-pale-tree', 60, 46],
  ['air-leaning-tree', 190, 38],
  ['air-bamboo', 330, 108],
  ['air-pale-tree-turned', 420, 48],
  ['air-leaning-tree-turned', 520, 40],
];

// the boxes of a tree's picture where the wind goes through its leaves
const CROWN = { stir: [[0, 0, 141, 62]] };

// the nearest last
const BEHIND = [
  ['leaning-tree', 4, -17, CROWN],
  ['carved-bed', 120, 167],
  ['lotus-stone', 208, 159],
  ['boulder-small', 170, 183],
  ['arch', 472, 39],
  ['step-stone', 560, 151],
  ['boulder-mid', 662, 157],
  ['leaning-tree-turned', 912, 7, CROWN],
  // the fall runs down behind it
  ['boulder', 924, 145, { airBehind: FALL_BEHIND }],
  ['log', 874, 112],
  ['boulder-turned', 1074, 128],
];

const ROCK = [
  ['low-way', 1021, 84],
  ['floor', 0, 0],
];

export const RIVER_SCENE = {
  plate: far({ parallax: 0.028, shiftX: -12 }),
  layers: [
    ...halfWay(HALF_WAY, { endsAt: MOUTH }),
    ...standing(BEHIND, { endsAt: MOUTH }),
    ...standing(ROCK, { order: ROCK_ORDER }),
  ],
  fronts: [],
  // the sky ends in the cave's mouth, under the edge of its roof
  cutAt: MOUTH,
  cutBlend: 32,
  ambient: RIVER_AIR,
  airBlend: 160,
};
