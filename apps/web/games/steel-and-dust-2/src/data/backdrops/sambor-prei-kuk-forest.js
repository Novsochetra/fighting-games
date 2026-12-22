import { birdsAcross, dustBack, dustFront, shaftsAt } from './sambor-prei-kuk-air.js';
import { front, overhead, plate } from './sambor-prei-kuk-layers.js';
import {
  candleLight,
  candlesLight,
  fireLight,
  lampsOf,
  lanternPostLight,
  nicheLight,
  spiritHouseLight,
  torchLight,
} from './sambor-prei-kuk-lamps.js';
import { wideFar, wideMid, wideNear } from './sambor-prei-kuk-wide-layers.js';

// in the sun a full glow bleaches the flame
const SUNLIT = 0.5;

// the spirit house in its shaft, the tappers' lantern and niche in the creek's cave, the candle in
// the gully's bank, the raiders' lamps in their tunnel and on its lookout, and their camp's fires
const FOREST_LAMPS = lampsOf([
  ...candlesLight(-78, 171, SUNLIT),
  ...spiritHouseLight(126, 168, SUNLIT),
  ...lanternPostLight(276, 200, 0.4),
  { name: 'glint-row', x: 270, y: 198, alpha: 0.45, flicker: 0.35 },
  ...nicheLight(318, 170, 0.5),
  ...candlesLight(592, 200, 0.7),
  ...candlesLight(728, 200, 0.8),
  ...fireLight(671, 96, SUNLIT),
  ...candlesLight(768, 200),
  ...fireLight(948, 184, 0.35),
  // the cook fire on the watch scaffold's near post
  ...candleLight(981, 176, 0.6),
  ...torchLight(1117, 168, SUNLIT),
]);

// the eight-sided tower given back by the old moat, its strokes sliding with the water
const TOWER_IN_WATER = { name: 'forest-mirror', x: 418, y: 160, frames: 4, period: 22 };

const FOREST_AIR = [
  shaftsAt('back', [
    [-210, -6, 'shaft-wide', 0.7],
    [40, 0, 'shaft-wide', 0.7],
    [250, -8, 'shaft-thin', 0.7],
    [470, 0, 'shaft-wide', 0.7],
    [700, -10, 'shaft-thin', 0.7],
  ]),
  // the shafts that fall on the spirit house's knoll and on the dead tree, and into each hollow
  shaftsAt('front', [
    [-150, -16, 'shaft-wide', 1],
    [126, -14, 'shaft-wide', 1],
    [262, 6, 'shaft-thin', 1],
    [478, 0, 'shaft-wide', 1],
    [872, -20, 'shaft-wide', 1],
  ]),
  {
    kind: 'lightSprites',
    plane: 'front',
    lights: [
      [-250, 181],
      [-80, 181],
      [40, 181],
      [130, 165],
      [262, 133],
      [420, 149],
      [700, 133],
      [900, 181],
      [1060, 181],
    ].map(([x, y], i) => ({
      name: i % 2 ? 'dapple-short' : 'dapple-long',
      ...{ x, y, alpha: 0.5, pulse: 300 + i * 40, sway: { reach: 3, period: 280 } },
    })),
  },
  FOREST_LAMPS,
  { kind: 'motes', plane: 'back', count: 26, drift: 0.4, top: 40, bottom: 176 },
  { kind: 'motes', plane: 'front', count: 10, drift: 1.1, top: 50, bottom: 186 },
  { kind: 'leaves', plane: 'front', count: 22, drift: 1.1, wind: 0.14, fleck: true },
  { kind: 'leaves', plane: 'back', count: 14, drift: 0.5, wind: 0.1, color: 'seeds' },
  {
    ...{ kind: 'butterflies', plane: 'back', margined: true },
    ...{ count: 4, top: 110, bottom: 170, drift: 0.6 },
  },
  birdsAcross([{ from: -60, to: 900, y: 66, speed: 0.9, every: 1500, start: 60 }], 0.35),
];

export const FOREST_SCENE = {
  plate: plate('back-forest'),
  grade: { multiply: ['morning', 0.08], sun: ['sunGold', 0.12, 'left', 'round'] },
  layers: [
    wideFar('forest-far', { flow: TOWER_IN_WATER }),
    wideMid('forest-mid'),
    wideNear('forest-near'),
    dustBack(158),
  ],
  fronts: [
    // the crowns stand with the road, so they open over the dead tree and hold the planks' boughs
    overhead('fo-canopy', {
      ...{ parallax: 1, shiftX: -300, bob: 0 },
      hang: { from: 54, to: 84, amount: 2, period: 300 },
    }),
    front('fo-front', { shiftX: -384, offsetY: 160 }),
    // its own banks, laid in clean steps
    { ...dustFront(192, 0.14), name: 'fo-dust-low' },
  ],
  ambient: FOREST_AIR,
  // the forest hands over to the old moat behind the raft zone's near trunk (raft-trunk-entry), not by
  // a cross-fade: the road's middle between the two zones
  cutAt: 1302,
};
