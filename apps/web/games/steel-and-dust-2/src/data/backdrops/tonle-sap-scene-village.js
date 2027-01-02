import { halfWay, sceneOf, waterGlints } from './tonle-sap-scene-make.js';

const LEFT = 68;
const { standing, afloat, water } = sceneOf(LEFT);

const STANDING = [
  ['lookout', 482, 69],
  ['house', 180, 19],
  ['pier-broken', 112, 145],
  ['pier', 438, 139],
  ['tree', 908, 27],
  ['post', 880, 107],
  ['post-turned', 1212, 102],
  ['bridge', 1082, 138],
  ['smoke-house', 1250, 41],
  ['dog', 322, 98],
  ['basket', 456, 135],
  ['cormorant', 532, 121],
];

const AFLOAT = [
  [['boat', 192, 174]],
  [
    ['boat-red', 320, 177],
    ['net', 352, 166],
  ],
  [['duck', 462, 187]],
  [['duck-brown', 488, 191]],
  [
    ['raft', 572, 174],
    ['trap-round', 690, 157],
  ],
  [['boat-covered', 742, 152]],
  [['duck', 1172, 185]],
  [['boat-turned', 1340, 176]],
];

const WADING = [
  ['egret-drinks', 150, 183],
  ['egret-drinks-turned', 1200, 184],
];

const PLANTS = [
  ['hyacinth', 4, 195],
  ['lotus', 392, 187],
  ['hyacinth-turned', 700, 196],
  ['lotus-turned', 1120, 187],
  ['hyacinth', 1480, 196],
];

// one fire's smoke is a few thin puffs, so the kilns' comes as several side by side
const CHIMNEY = [1477, 1480, 1483, 1479].map((x, i) => ({ x: LEFT + x, y: 47 - i }));

export const VILLAGE_SCENE = {
  plate: { name: 'ts-village-far', parallax: 0.021, shiftX: 8 },
  layers: [
    ...halfWay('ts-village-middle', { width: 560, top: 110, shiftX: 20 }),
    ...standing(STANDING),
    ...water('village-water-back', { width: 1632, top: 183, sides: [-1], period: 260 }),
    ...afloat(AFLOAT),
    ...standing(WADING),
  ],
  fronts: [
    ...water('village-water-front', { width: 1632, top: 198, sides: [-1, 1], period: 210 }),
    ...standing(PLANTS),
  ],
  ambient: [
    { kind: 'smoke', plane: 'back', emitters: CHIMNEY, drift: 1 },
    ...waterGlints(LEFT, {
      spans: [
        [64, 388],
        [462, 696],
        [760, 1116],
        [1190, 1476],
      ],
      color: 'jadeGlints',
    }),
  ],
};
