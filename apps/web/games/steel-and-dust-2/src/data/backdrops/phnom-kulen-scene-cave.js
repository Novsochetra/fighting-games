import { CAVE_AIR, FALLS_MIST } from './phnom-kulen-air-cave.js';
import { kulenScene, withAirBehind } from './phnom-kulen-scene-make.js';

const LEFT = -296;
const { standing, halfWay, far } = kulenScene({ left: LEFT, art: 'cave' });

// from its mouth to where the day comes in again
const INSIDE = [LEFT + 20, LEFT + 1152 + 24];

// the falling water in the far picture, between its stones
const FALLS = [
  [32, 69, 8, 41],
  [40, 23, 8, 102],
  [48, 15, 16, 130],
  [64, 9, 16, 150],
  [80, 5, 16, 158],
  [96, 14, 16, 148],
  [112, 35, 16, 110],
  [224, 97, 8, 51],
  [232, 42, 8, 115],
  [240, 23, 16, 140],
  [336, 69, 16, 50],
  [352, 67, 16, 69],
  [368, 55, 16, 86],
  [384, 63, 16, 69],
  [400, 76, 16, 40],
];

const HALF_WAY = [
  ['haze-drip', 20, 15],
  ['haze-spire', 120, 115],
  ['haze-drip-small', 190, 11],
  ['haze-drip-turned', 400, 17],
  ['haze-spire-small', 480, 138],
  ['haze-drip', 560, 11],
  ['haze-spire', 330, 115],
];

// the nearest last
const BEHIND = [
  ['tower', 150, 17],
  ['spire-1', 436, 128],
  ['spire-2', 742, 112],
  ['flowstone', 560, 173],
  ['plank-bridge', 462, 124],
  ['spire-1-turned', 1060, 128],
  ['spire-3', 620, 178],
];

export const CAVE_SCENE = {
  plate: far({ parallax: 0.028, shiftX: -12, pours: FALLS }),
  layers: [
    ...withAirBehind(halfWay(HALF_WAY, { within: INSIDE }), FALLS_MIST),
    ...standing(BEHIND, { within: INSIDE }),
  ],
  fronts: [],
  // the day begins under the last of its roof
  cutAt: INSIDE[1],
  cutBlend: 32,
  ambient: CAVE_AIR,
  airBlend: 160,
};
