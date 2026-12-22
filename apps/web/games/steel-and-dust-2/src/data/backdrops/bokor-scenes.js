import { CELLAR_AIR, HEATH_AIR, ROAD_AIR, ROOF_AIR, TERRACE_AIR } from './bokor-air.js';
import { BEACON_LIT } from './bokor-lights.js';
import { ROOF_FOG_RISING } from './bokor-water.js';

const veils = (cover) => [
  { name: `fog-veil-${cover}`, parallax: 0.04, drift: -0.12, fade: true },
  { name: `fog-veil-${cover}`, parallax: 0.3, drift: -0.3, offsetY: -16, fade: true },
];
const LOW_BACK = { name: 'fog-low-back', parallax: 0.6, drift: -0.18, fade: true };
const LOW_FRONT = { name: 'fog-low-front', parallax: 1.15, drift: -0.3 };

export const BOKOR_SCENES = {
  road: {
    plate: { name: 'back-road', parallax: 0.03 },
    grade: { multiply: ['silver', 0.1], sun: ['silverRim', 0.05, 'left'] },
    layers: [
      veils(10)[0],
      { name: 'road-far', parallax: 0.12, shiftX: 200, fade: true },
      // they stand on the road's own line, so under the cable car's open sky they sink into the
      // cloud with the road (`carryLayers`), never hang fixed over the sea
      { name: 'road-mid', parallax: 0.25, fade: true, ride: false },
      veils(10)[1],
      { name: 'road-near', parallax: 0.45, offsetY: -6, fade: true, ride: false },
      LOW_BACK,
    ],
    fronts: [LOW_FRONT, { name: 'road-front', parallax: 1.3 }],
    ambient: ROAD_AIR,
  },
  heath: {
    plate: { name: 'back-heath', parallax: 0.03 },
    grade: { multiply: ['cloud', 0.18] },
    layers: [
      veils(24)[0],
      // off the cable car's open sky, so nothing of the ridge floats past the cloud before the car
      // reaches its rock
      { name: 'heath-far', parallax: 0.12, shiftX: 260, fade: true, ride: false },
      { name: 'heath-mid', parallax: 0.25, fade: true, ride: false },
      veils(24)[1],
      { name: 'heath-near', parallax: 0.45, fade: true, ride: false },
      LOW_BACK,
    ],
    fronts: [LOW_FRONT, { name: 'heath-front', parallax: 1.3 }],
    ambient: HEATH_AIR,
  },
  terrace: {
    plate: { name: 'back-heath', parallax: 0.03, offsetY: -8 },
    grade: { multiply: ['rainWash', 0.24] },
    layers: [
      veils(14)[0],
      {
        name: 'hotel-long',
        parallax: 0.3,
        anchor: 'zone',
        fade: true,
        lights: [
          [379, 73],
          [473, 74],
          [442, 106],
          [347, 106],
        ],
      },
      LOW_BACK,
    ],
    fronts: [{ name: 'hotel-front', parallax: 1.2, offsetY: 30 }],
    ambient: TERRACE_AIR,
  },
  cellar: {
    plate: { name: 'back-cellar', parallax: 0.05 },
    grade: { multiply: ['cellarWash', 0.12] },
    layers: [
      {
        name: 'back-cellar-long',
        parallax: 0.6,
        anchor: 'zone',
        lights: [
          [113, 60],
          [245, 60],
          [377, 60],
          [509, 60],
          [641, 60],
          [773, 60],
        ],
      },
    ],
    fronts: [],
    ambient: CELLAR_AIR,
  },
  roof: {
    plate: { name: 'back-roof', parallax: 0.03 },
    grade: {
      multiply: ['moonWash', 0.28],
      sun: ['moonRim', 0.08, 'left'],
      phaseTwo: { multiply: ['lampsOut', 0.36] },
    },
    layers: [
      // faded with the roof's plate, so none of it shows in the cellars' lift hall below
      { name: 'fog-sea-far', parallax: 0.06, drift: -0.1, fade: true },
      { name: 'roof-skyline', parallax: 0.3, fade: true },
    ],
    fronts: [
      { name: 'fog-wisps', parallax: 1.05, drift: -0.4, fade: true },
      { name: 'roof-front', parallax: 1.15, fade: true },
      // below the roof's edge only, with no ground fog over the tiles, so the skylight well shows
      { name: 'fog-sea-front', parallax: 1.1, drift: -0.2, fade: true, offsetY: 8 },
    ],
    ambient: ROOF_AIR,
    phaseTwo: ROOF_FOG_RISING,
    afterBoss: [BEACON_LIT],
    // or the boss and his raiders keep their desert tan under the moon
    enemyTint: ['moonlit', 0.3],
  },
};
