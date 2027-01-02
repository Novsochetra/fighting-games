import { AIR_UNDER_THE_TREES, TRAIL_AIR } from './phnom-kulen-air-trail.js';
import { ROCK_ORDER, kulenScene, withAirBehind } from './phnom-kulen-scene-make.js';

const LEFT = -300;
const { standing, halfWay, far } = kulenScene({ left: LEFT, art: 'trail' });

const MIST = [
  ['mist-pale-tree', 92, 46],
  ['mist-lychee', 210, 72],
  ['mist-pale-tree-turned', 352, 50],
  ['mist-lychee-turned', 452, 76],
  ['mist-pale-tree', 560, 40],
  ['mist-lychee', 640, 78],
  ['mist-pale-tree-turned', 760, 46],
];

// the boxes of a tree's picture where the wind goes through its leaves
const LYCHEE = { stir: [[0, 0, 158, 104]] };
const PALE = { stir: [[0, 0, 59, 44]] };
const BAMBOO = { stir: [[0, 0, 61, 62]] };

// the nearest last
const BEHIND = [
  ['lychee', 130, -6, LYCHEE],
  ['pale-tree', 612, -39],
  ['bridge', 640, 98],
  ['pale-tree-turned', 890, -39],
  ['bamboo', 1180, 68, BAMBOO],
  ['boulder', 916, 91],
  ['pale-tree', 1250, -23, PALE],
  ['boulder-turned', 1222, 105],
  ['trunk', 1281, 115],
  ['bamboo-turned', 1374, 55, BAMBOO],
  ['platform', 1444, 55],
  ['lychee-turned', 1560, 2, LYCHEE],
];

// the rock itself: the camp's slab lies let into the ground before it
const ROCK = [
  ['old-rock', 1054, 92],
  ['floor', 0, 0],
  ['camp', 270, 21],
];

export const TRAIL_SCENE = {
  // as far off as it goes without an end of it in the view on the zone's last screen
  plate: far({ parallax: 0.026, shiftX: 10 }),
  layers: [
    ...halfWay(MIST),
    ...withAirBehind(standing(BEHIND), AIR_UNDER_THE_TREES),
    ...standing(ROCK, { order: ROCK_ORDER }),
  ],
  fronts: [],
  ambient: TRAIL_AIR,
  airBlend: 160,
};
