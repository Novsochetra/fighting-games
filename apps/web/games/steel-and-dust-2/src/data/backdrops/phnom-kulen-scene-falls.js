import { FALLS_AIR, OVER_THE_VALLEY, SPRAY } from './phnom-kulen-air-falls.js';
import { ROCK_ORDER, kulenScene, withAirBehind } from './phnom-kulen-scene-make.js';

const LEFT = -296;
const { standing, halfWay, far } = kulenScene({ left: LEFT, art: 'falls' });

// the sky opens under the last of the cave's roof
const OUTSIDE = { within: [LEFT + 24, Infinity] };

// the Great Fall in the far picture, down to where its spray begins
const GREAT_FALL = [
  [168, 46, 8, 95],
  [176, 28, 8, 113],
  [184, 27, 16, 114],
  [200, 27, 16, 114],
  [216, 27, 16, 114],
  [232, 27, 16, 114],
  [248, 27, 16, 114],
];

const HALF_WAY = [
  ['spray-pale-tree', 160, 46],
  ['spray-needle', 250, 46],
  ['spray-tree', 330, 95],
  ['spray-pale-tree-turned', 440, 50],
  ['spray-needle-turned', 560, 50],
];

// the boxes of a tree's picture where the wind goes through its leaves
const PINE = { stir: [[0, 0, 88, 52]] };

// the nearest last
const BEHIND = [
  ['stage', 486, 3],
  // it grows out of the needle, which hides where its rock was cut
  ['twisted-tree', 842, 16, PINE],
  ['needle', 896, 35],
  ['crane', 954, 89],
  ['lift-floor', 1026, 97],
  // its posts go down behind the edge of the rock
  ['awning', 393, 110],
];

// the bush hangs from behind the last edge of the cave's roof
const ROCK = [
  ['cliff', 734, 84],
  ['ledge', 160, 136],
  ['floor', 0, 0],
  ['hanging-bush', 34, 38],
];

export const FALLS_SCENE = {
  plate: far({ parallax: 0.028, shiftX: -12, pours: GREAT_FALL }),
  layers: [
    ...withAirBehind(halfWay(HALF_WAY, OUTSIDE), SPRAY),
    ...withAirBehind(standing(BEHIND, OUTSIDE), OVER_THE_VALLEY),
    ...standing(ROCK, { order: ROCK_ORDER }),
  ],
  fronts: [],
  ambient: FALLS_AIR,
  airBlend: 160,
};
