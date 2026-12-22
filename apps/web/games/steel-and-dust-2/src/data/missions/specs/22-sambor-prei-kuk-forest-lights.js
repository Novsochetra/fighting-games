import { lampOn, shadeOn } from './22-sambor-prei-kuk-lights.js';

// long shadows of the trunks beside the way in lie across the path, the sun between them
const LONG_SHADOWS = [
  [-292, -236],
  [-196, -112],
  [-64, -18],
  [30, 70],
].map((span) => shadeOn(span, [6, -32], 0.34, { ends: [12, 12], brow: 0 }));

// each cave cools from its mouths to its back, and its lip and the lamp in it are warm
const CAVES = [
  shadeOn([190, 346], [40, -16], [0.16, 0.38, 0.16], { foot: 6 }),
  shadeOn([638, 794], [24, -16], [0.24, 0.42, 0.26], { foot: 6 }),
];

// the big masses take the light on their upper left and the shade on their lower right
const FORMS = [
  shadeOn([84, 200], [16, -32], [0.04, 0.3], { ends: [0, 16] }),
  shadeOn([372, 472], [32, -32], [0.04, 0.34], { ends: [0, 16] }),
  shadeOn([612, 648], [32, -32], [0.06, 0.26], { ends: [0, 16] }),
  shadeOn([980, 1172], [24, -32], [0.04, 0.24], { ends: [0, 40] }),
  shadeOn([460, 620], [2, -32], 0.2),
  // the gully's far bank stands back in the shade
  shadeOn([468, 580], [30, -16], [0.3, 0.42, 0.34], { ends: [0, 0], onWall: true }),
];

// what each lamp's light falls on: the bank by the way in, the leaves behind the spirit house's candles,
// the creek's cave, the raiders' tunnel, the candle in the gully's bank, the cook fire's ground and bricks,
// the torch's palisade
const LAMPLIGHT = [
  lampOn('oil-lamp', -78, 13, { reach: 34, strength: 0.7 }),
  lampOn('candles', 103, 16, { reach: 22, strength: 0.5 }),
  lampOn('candles', 151, 16, { reach: 22, strength: 0.5 }),
  lampOn('lantern-post', 276, -16, { reach: 50 }),
  lampOn('niche', 318, 12, { reach: 46, floorRise: -16 }),
  lampOn('candles', 728, -16, { reach: 50 }),
  lampOn('oil-lamp', 768, -16, { reach: 42 }),
  lampOn('candle', 592, -16, { strength: 0.6 }),
  lampOn('brazier', 948, 0, { reach: 58, strength: 0.6 }),
  lampOn('torch', 1117, 16, { reach: 44, strength: 0.45 }),
];

export const FOREST_LIGHTS = [
  {
    ...{ kind: 'cone', color: 'cone', at: 126, topRise: 200, floorRise: 16, slant: 44 },
    ...{ topWidth: 34, floorWidth: 70, alpha: [0.16, 0.05], pool: 0.14 },
  },
  ...LONG_SHADOWS,
  ...CAVES,
  ...FORMS,
  ...LAMPLIGHT,
];
