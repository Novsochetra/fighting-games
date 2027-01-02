import { CAVE_AIR, FALLS_MIST } from './phnom-kulen-air-cave.js';
import { CAVE_ROCK_ORDER, kulenScene, withAirBehind } from './phnom-kulen-scene-make.js';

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

// they hang from behind the roof's edge, which covers where each was cut
const HANGING = [
  ['roots-long', 70, 49],
  ['drip-2', 92, 49],
  ['drip-3', 456, 32],
  ['drip-4', 520, 16],
  ['drip-1', 590, 21],
  ['drip-3-turned', 640, 28],
  ['drip-1', 748, 36],
  ['drip-5', 830, 32],
  ['drip-4', 880, 20],
  ['roots', 1000, 24],
  ['drip-2-turned', 1024, 37],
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

// the rock itself, whose broken ends stand before the last of the river and the first of the falls
const WHOLE = { within: [LEFT - 69, LEFT + 1270] };
const ROCK = [
  ['tunnel-wall', 848, 104],
  ['floor', -69, 0, WHOLE],
  ['tunnel-roof', 832, 77],
  ['roof', -65, 0, WHOLE],
];

export const CAVE_SCENE = {
  plate: far({ parallax: 0.028, shiftX: -12, pours: FALLS }),
  layers: [
    ...withAirBehind(halfWay(HALF_WAY, { within: INSIDE }), FALLS_MIST),
    ...standing([...HANGING, ...BEHIND], { within: INSIDE }),
    ...standing(ROCK, { within: INSIDE, order: CAVE_ROCK_ORDER }),
  ],
  fronts: [],
  // the day begins under the last of its roof
  cutAt: INSIDE[1],
  cutBlend: 32,
  ambient: CAVE_AIR,
  airBlend: 160,
};
