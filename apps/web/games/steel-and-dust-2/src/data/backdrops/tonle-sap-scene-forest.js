import { sceneOf, waterGlints } from './tonle-sap-scene-make.js';

const LEFT = -192;
const { standing, afloat, water } = sceneOf(LEFT);

const STANDING = [['forest-snag', 86, 25]];
const IN_THE_WATER = [
  ['forest-owl', 126, 45],
  ['forest-bridge', 788, 159],
];
const AFLOAT = [[['forest-turtles', 556, 187]]];
const PLANTS = [
  ['forest-plants', 250, 198],
  ['forest-plants-turned', 700, 198],
];

export const FOREST_SCENE = {
  plate: { name: 'ts-forest-far', parallax: 0.027, shiftX: -11 },
  layers: [
    ...standing(STANDING),
    ...water('forest-water-back', { width: 1248, top: 172, sides: [-1, 1], period: 260 }),
    ...standing(IN_THE_WATER),
    ...afloat(AFLOAT),
  ],
  fronts: [
    ...water('forest-water-front', { width: 1248, top: 198, sides: [-1, 1], period: 210 }),
    ...standing(PLANTS),
  ],
  // its mist thins out under the first of the wreck
  airBlend: 200,
  ambient: [
    { kind: 'mist', plane: 'back', color: 'forestMist', y: 150, height: 26, drift: 0.3 },
    { kind: 'fireflies', plane: 'front', count: 7, drift: 1.1, top: 70, bottom: 170 },
    ...waterGlints(LEFT, {
      spans: [
        [96, 250],
        [330, 690],
        [780, 1000],
      ],
      color: 'reedGlints',
    }),
  ],
};
