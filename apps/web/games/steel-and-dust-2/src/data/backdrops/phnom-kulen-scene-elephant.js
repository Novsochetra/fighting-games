import { ELEPHANT_AIR, HONEY_HAZE } from './phnom-kulen-air-elephant.js';
import { ROCK_ORDER, kulenScene, withAirBehind } from './phnom-kulen-scene-make.js';

const { standing, halfWay, far } = kulenScene({ left: -296, art: 'elephant' });

const HALF_WAY = [
  ['mist-tall-tree', 40, 22],
  ['mist-tower', 180, 62],
  ['mist-frangipani-turned', 330, 60],
  ['mist-tall-tree-turned', 560, 26],
];

// the boxes of a tree's picture where the wind goes through its leaves
const TALL = { stir: [[0, 0, 57, 84]] };
const BLOSSOMS = { stir: [[0, 0, 143, 66]] };

// the nearest last
const BEHIND = [
  ['tall-tree', 52, 6, TALL],
  ['elephant', 404, 33],
  ['broken-wall', 612, 144],
  ['frangipani', 820, 56, BLOSSOMS],
  ['tower', 984, -11],
];

export const ELEPHANT_SCENE = {
  // its picture is narrower than the others', so it goes by a little slower
  plate: far({ parallax: 0.023, shiftX: -9 }),
  layers: [
    ...halfWay(HALF_WAY),
    ...withAirBehind(standing(BEHIND), HONEY_HAZE),
    ...standing([['floor', 0, 0]], { order: ROCK_ORDER }),
  ],
  fronts: [],
  ambient: ELEPHANT_AIR,
  airBlend: 160,
};
